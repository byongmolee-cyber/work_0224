from app.services.translation_service import TranslationService


class FakeAdapter:
    def translate(self, text: str, source: str, target: str) -> str:
        return f"{target}:{text}"


def test_translate_korean_success():
    service = TranslationService(adapter=FakeAdapter())

    result = service.translate_korean("안녕하세요")

    assert result["en"]["text"] == "en:안녕하세요"
    assert result["es"]["text"] == "es:안녕하세요"
    assert result["ar"]["text"] == "ar:안녕하세요"


def test_translate_korean_empty_text_raises_value_error():
    service = TranslationService(adapter=FakeAdapter())

    try:
        service.translate_korean("  ")
        assert False, "ValueError가 발생해야 합니다."
    except ValueError:
        assert True
