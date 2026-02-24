from __future__ import annotations

import base64
import sys
from io import BytesIO
from pathlib import Path

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from gtts import gTTS

from app.config import TARGET_LANGUAGES
from app.schemas import AudioRequest, TranslateRequest
from app.services.translation_service import DeepTranslatorAdapter, TranslationService

if getattr(sys, "frozen", False):
    RESOURCE_DIR = Path(sys._MEIPASS) / "app"
else:
    RESOURCE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="Korean Multi Translator")
app.mount("/static", StaticFiles(directory=RESOURCE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=str(RESOURCE_DIR / "templates"))

translation_service = TranslationService(adapter=DeepTranslatorAdapter())


@app.get("/", response_class=HTMLResponse)
def home(request: Request) -> HTMLResponse:
    ordered_languages = [(code, TARGET_LANGUAGES[code]) for code in TARGET_LANGUAGES]
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={"languages": ordered_languages},
    )


@app.post("/api/input")
def input_api(payload: TranslateRequest):
    return {"text": payload.text}


@app.post("/api/output")
def output_api(payload: TranslateRequest):
    try:
        outputs = translation_service.translate_korean(payload.text)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"번역 실패: {exc}") from exc

    return {
        "input": payload.text,
        "outputs": outputs,
    }


@app.post("/api/audio")
def audio_api(payload: AudioRequest):
    if payload.lang not in TARGET_LANGUAGES:
        raise HTTPException(status_code=400, detail="지원하지 않는 언어 코드입니다.")

    try:
        stream = BytesIO()
        tts = gTTS(text=payload.text, lang=payload.lang)
        tts.write_to_fp(stream)
        audio_b64 = base64.b64encode(stream.getvalue()).decode("utf-8")
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"오디오 생성 실패: {exc}") from exc

    return {
        "lang": payload.lang,
        "audio_base64": audio_b64,
        "mime_type": "audio/mpeg",
    }
