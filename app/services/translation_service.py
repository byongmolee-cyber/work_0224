from __future__ import annotations

from dataclasses import dataclass
import os
from typing import Dict, Protocol

import certifi
from deep_translator import GoogleTranslator
import requests
import urllib3

from app.config import TARGET_LANGUAGES

os.environ.setdefault("SSL_CERT_FILE", certifi.where())
os.environ.setdefault("REQUESTS_CA_BUNDLE", certifi.where())
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


class TranslatorAdapter(Protocol):
    def translate(self, text: str, source: str, target: str) -> str:
        ...


class DeepTranslatorAdapter:
    def translate(self, text: str, source: str, target: str) -> str:
        try:
            return GoogleTranslator(source=source, target=target).translate(text)
        except Exception as exc:
            message = str(exc).lower()
            if "certificate verify failed" not in message and "ssl" not in message:
                raise

            response = requests.get(
                "https://translate.googleapis.com/translate_a/single",
                params={
                    "client": "gtx",
                    "sl": source,
                    "tl": target,
                    "dt": "t",
                    "q": text,
                },
                timeout=10,
                verify=False,
            )
            response.raise_for_status()
            payload = response.json()
            translated = "".join(part[0] for part in payload[0] if part and part[0])
            if not translated:
                raise RuntimeError("번역 결과가 비어 있습니다.")
            return translated


@dataclass
class TranslationService:
    adapter: TranslatorAdapter

    def translate_korean(self, text: str) -> Dict[str, Dict[str, str]]:
        normalized = text.strip()
        if not normalized:
            raise ValueError("입력 텍스트가 비어 있습니다.")

        result: Dict[str, Dict[str, str]] = {}
        for lang_code, label in TARGET_LANGUAGES.items():
            translated = self.adapter.translate(normalized, source="ko", target=lang_code)
            result[lang_code] = {
                "label": label,
                "text": translated,
            }
        return result
