"""
Database models for the AI Empathy Diary.
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime
from app.database import Base


class DiaryEntry(Base):
    """
    Diary entry model representing a user's emotional journal entry.

    Attributes:
        id: Primary key, auto-incremented
        text: The user's diary entry text
        emotion: Detected emotion category
        ai_response: AI-generated empathetic response
        created_at: Timestamp of entry creation
    """
    __tablename__ = "diary_entries"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    text = Column(Text, nullable=False)
    emotion = Column(String(50), nullable=False)
    ai_response = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

    def __repr__(self):
        return f"<DiaryEntry(id={self.id}, emotion={self.emotion}, created_at={self.created_at})>"
