from typing import Literal
from pydantic import BaseModel, Field, field_validator, model_validator


class Question(BaseModel):
    question: str

    @field_validator('question')
    @classmethod
    def nonempty(cls, value):
        value = value.strip()
        if not value:
            raise ValueError('Question must not be empty')
        return value


class Citation(BaseModel):
    file: str = Field(min_length=1)
    heading: str = Field(min_length=1)


class Reply(BaseModel):
    answer: str = Field(min_length=1)
    citations: list[Citation]
    status: Literal['answered', 'not_found']

    @model_validator(mode='after')
    def validate_citations(self):
        if self.status == 'answered' and not self.citations:
            raise ValueError('Answered replies require citations')
        if self.status == 'not_found' and self.citations:
            raise ValueError('Not found replies cannot cite documents')
        return self
