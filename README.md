# 다국어 번역기 (Python + FastAPI)

한국어 문장을 입력하면 아래 언어로 번역하고, 각 언어 우측 스피커 버튼으로 발음을 들을 수 있는 번역기 도구입니다.

## 프로젝트 목표와 필요성

- 한국어 문장을 여러 언어로 빠르게 확인할 수 있는 실용 도구 제공
- 해외 사용자와의 기본 커뮤니케이션 지원
- 텍스트 번역 + 발음 확인(오디오)까지 한 화면에서 처리

## 구현 범위 (필수 사항 반영)

- 핵심 로직: 한국어 -> 다국어 번역 서비스
- 핵심 로직 테스트: 단위 테스트 + API 테스트
- API: Input / Output / Audio 엔드포인트
- UI: 입력창, OK 버튼, 언어별 결과창, 스피커 버튼
- 실행 가능 상태: 로컬 실행 + `exe` 빌드 스크립트 제공

## 지원 언어

아래 순서로 표시됩니다.

1. 영어 (`en`)
2. 스페인어 (`es`)
3. 프랑스어 (`fr`)
4. 독일어 (`de`)
5. 일본어 (`ja`)
6. 중국어 (`zh-CN`)
7. 아랍어 (`ar`)

## 추가 구현

UI 에서 아랍어 아래쪽에 
배속 [프로그래스 바] 를 만들고, 범위는 0~2배로 만들어 줘.
그래서, 스피커 아이콘을 눌렀을 때, 해당 배속으로 소리가 나올 수 있도록 조정해 줘.
다른 부분은 정상 동작하니, 손대지 않아도 돼.


## 핵심 로직

`TranslationService.translate_korean(text)`

1. 입력 텍스트 공백 제거 및 유효성 검사
2. 대상 언어 목록을 순회하며 번역 수행
3. `{"언어코드": {"label": "언어명", "text": "번역문"}}` 형태로 반환

## API 명세 (요청/응답 구조)

### 1) Input API

- `POST /api/input`
- 요청

```json
{
	"text": "안녕하세요"
}
```

- 응답

```json
{
	"text": "안녕하세요"
}
```

### 2) Output API

- `POST /api/output`
- 요청

```json
{
	"text": "안녕하세요"
}
```

- 응답 예시

```json
{
	"input": "안녕하세요",
	"outputs": {
		"en": {"label": "영어", "text": "Hello"},
		"es": {"label": "스페인어", "text": "Hola"},
		"fr": {"label": "프랑스어", "text": "Bonjour"},
		"de": {"label": "독일어", "text": "Hallo"},
		"ja": {"label": "일본어", "text": "こんにちは"},
		"zh-CN": {"label": "중국어", "text": "你好"},
		"ar": {"label": "아랍어", "text": "مرحبا"}
	}
}
```

### 3) Audio API

- `POST /api/audio`
- 요청

```json
{
	"lang": "en",
	"text": "Hello"
}
```

- 응답

```json
{
	"lang": "en",
	"audio_base64": "...",
	"mime_type": "audio/mpeg"
}
```

## UI 배치

상단 입력 + 하단 언어별 출력 구조:

- 한국어 `[한글 입력] [ok 버튼]`
- 영어 `[영어 출력부] [스피커]`
- 스페인어 `[출력부] [스피커]`
- 프랑스어 `[출력부] [스피커]`
- 독일어 `[출력부] [스피커]`
- 일본어 `[출력부] [스피커]`
- 중국어 `[출력부] [스피커]`
- 아랍어 `[출력부] [스피커]`

## 환경 셋업

Python 3.13 기준

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## 실행 방법

### 방법 1: 배치 파일 실행

```bat
run_exe.bat
```

### 방법 2: 직접 실행

```bash
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

브라우저에서 `http://127.0.0.1:8000` 접속

## 테스트 코드

```bash
pytest -q
```

- 핵심 로직 테스트: `tests/test_translation_service.py`
- API 테스트: `tests/test_api.py`

## 실행 파일(exe) 생성

```bat
run_exe.bat
```

직접 명령으로 빌드할 때:

```bash
pyinstaller --noconfirm --onefile --name translator_tool --add-data "app\templates;app\templates" --add-data "app\static;app\static" run_server.py
```

생성 결과:

- `dist/translator_tool.exe`

실행 후 브라우저에서 `http://127.0.0.1:8000` 접속

더블클릭 실행 + 브라우저 자동 오픈:

```bat
run_exe.bat
```

기본 포트는 `8010`이며, 배치 파일의 `PORT` 값을 바꿔서 사용 가능합니다.



