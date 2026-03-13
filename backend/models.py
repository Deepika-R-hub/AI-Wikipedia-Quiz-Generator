"""
Database models and Pydantic schemas
"""
from sqlalchemy import Column, Integer, String, DateTime, Text
from datetime import datetime
from database import Base
from pydantic import BaseModel
from typing import List

# SQLAlchemy Model
class QuizEntry(Base):
    __tablename__ = "quiz_entries"
    
    id = Column(Integer, primary_key=True, index=True)
    url = Column(String, nullable=False)
    title = Column(String, nullable=False)
    quiz_data = Column(Text, nullable=False)  # JSON string
    date_generated = Column(DateTime, default=datetime.utcnow)

# Pydantic Models for API
class QuizQuestion(BaseModel):
    question: str
    options: List[str]
    answer: str

class QuizOutput(BaseModel):
    title: str
    summary: str
    key_entities: List[str]
    questions: List[QuizQuestion]

class QuizRequest(BaseModel):
    url: str

class QuizHistoryItem(BaseModel):
    id: int
    url: str
    title: str
    date_generated: datetime

    class Config:
        from_attributes = True

class QuizResponse(BaseModel):
    id: int
    url: str
    title: str
    summary: str
    key_entities: List[str]
    questions: List[QuizQuestion]
    date_generated: datetime