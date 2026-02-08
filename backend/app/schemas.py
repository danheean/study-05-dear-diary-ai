"""
Pydantic schemas for request/response validation.
"""
from datetime import datetime
from typing import List
from pydantic import BaseModel, Field, field_validator


class AnalyzeRequest(BaseModel):
    """Request schema for analyzing diary entry."""
    text: str = Field(
        ...,
        min_length=3,
        max_length=300,
        description="Diary entry text (3-300 characters)"
    )

    @field_validator('text')
    @classmethod
    def validate_text(cls, v: str) -> str:
        """Validate and clean text input."""
        v = v.strip()
        if len(v) < 3:
            raise ValueError("Text must be at least 3 characters long")
        return v


class AnalyzeResponse(BaseModel):
    """Response schema for analysis result."""
    emotion: str = Field(..., description="Detected emotion category")
    ai_response: str = Field(..., description="AI-generated empathetic response")

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "emotion": "행복",
                    "ai_response": "정말 좋은 하루를 보내셨네요! 그런 기쁨을 느낄 수 있다는 것이 얼마나 소중한지 알아요. 이 순간을 충분히 음미하세요."
                }
            ]
        }
    }


class CreateEntryRequest(BaseModel):
    """Request schema for creating a diary entry."""
    text: str = Field(..., min_length=3, max_length=300)
    emotion: str = Field(..., max_length=50)
    ai_response: str = Field(...)


class DiaryEntryResponse(BaseModel):
    """Response schema for a single diary entry."""
    id: int
    text: str
    emotion: str
    ai_response: str
    created_at: datetime

    model_config = {
        "from_attributes": True
    }


class DiaryEntriesResponse(BaseModel):
    """Response schema for list of diary entries."""
    entries: List[DiaryEntryResponse]
    total: int


class ErrorResponse(BaseModel):
    """Error response schema."""
    error: str
    detail: str = ""

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "error": "Analysis failed",
                    "detail": "OpenRouter API timeout"
                }
            ]
        }
    }
