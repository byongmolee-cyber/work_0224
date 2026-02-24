from pydantic import BaseModel, Field


class TranslateRequest(BaseModel):
    text: str = Field(min_length=1, description="한국어 입력 문장")


class AudioRequest(BaseModel):
    text: str = Field(min_length=1, description="음성으로 변환할 문장")
    lang: str = Field(min_length=2, description="언어 코드")
