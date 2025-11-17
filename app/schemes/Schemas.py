"""Pydantic schemas for request/response validation."""
from datetime import datetime
from typing import List
from pydantic import BaseModel, Field, constr, ConfigDict


class QuestionBase(BaseModel):
    """Shared properties for question creation."""

    # min_length > 0 for empty questions prevention
    text: constr(strip_whitespace=True, min_length=1) = Field(..., json_schema_extra={"example": "Что такое FastAPI?"})


class QuestionCreate(QuestionBase):
    """Schema for creating a question."""
    pass


class AnswerInQuestion(BaseModel):
    """Answer representation when embedded inside QuestionOut."""
    id: int
    user_id: str
    text: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class QuestionOut(BaseModel):
    """Question with nested answers for GET /questions/{id}."""
    id: int
    text: str
    created_at: datetime
    answers: List[AnswerInQuestion] = []

    model_config = ConfigDict(from_attributes=True)


class AnswerBase(BaseModel):
    """Shared properties for creating an answer."""

    # min_length > 0 for empty username/question prevention
    user_id: constr(strip_whitespace=True, min_length=1)
    text: constr(strip_whitespace=True, min_length=1)


class AnswerCreate(AnswerBase):
    """Schema for creating an answer."""
    pass


class AnswerOut(BaseModel):
    """Schema returned for answer endpoints."""
    id: int
    question_id: int
    user_id: str
    text: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
