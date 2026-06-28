from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime, Boolean, ForeignKey
from sqlalchemy.orm import declarative_base, relationship
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    
    id = Column(Integer, primary_key=True)
    username = Column(String(100), nullable=False, unique=True)
    email = Column(String(200), nullable=False, unique=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    bio = Column(Text, nullable=True)          # NEW in migration 2
    is_active = Column(Boolean, default=True)  # NEW in migration 2
    
    interviews = relationship("Interview", back_populates="user")

class Interview(Base):
    __tablename__ = 'interviews'
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    title = Column(String(200), nullable=False)
    scheduled_at = Column(DateTime, nullable=True)
    
    user = relationship("User", back_populates="interviews")

class Question(Base):
    __tablename__ = 'questions'
    
    id = Column(Integer, primary_key=True)
    content = Column(Text, nullable=False)
    difficulty = Column(String(50), default='medium')


class Answer(Base):
    __tablename__ = 'answers'
    
    id = Column(Integer, primary_key=True)
    interview_id = Column(Integer, ForeignKey('interviews.id'), nullable=False)
    question_id = Column(Integer, ForeignKey('questions.id'), nullable=False)
    response_text = Column(Text, nullable=True)
    score = Column(Integer, nullable=True)
