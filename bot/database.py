import os
from datetime import datetime

from sqlalchemy import create_engine, Column, Integer, String, DateTime, Text, Boolean, JSON
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg2://user:password@db:5432/chatbot_db"
)

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_recycle=300,
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


class Client(Base):
    __tablename__ = "clients"

    id = Column(Integer, primary_key=True)
    phone_number = Column(String, unique=True, index=True, nullable=False)
    status_funil = Column(String, default="new_lead")
    last_interaction_at = Column(DateTime, default=datetime.utcnow)
    first_contact_at = Column(DateTime, default=datetime.utcnow)
    lead_score = Column(Integer, default=0)
    total_spent = Column(Integer, default=0)
    metadata_json = Column(JSON, default=dict)


class MessageLog(Base):
    __tablename__ = "message_logs"

    id = Column(Integer, primary_key=True)
    chat_id = Column(String, index=True, nullable=False)
    message_id = Column(String, unique=True, index=True, nullable=False)
    user_message = Column(Text, nullable=False)
    bot_response = Column(Text)
    timestamp = Column(DateTime, default=datetime.utcnow)
    intent = Column(String)
    processed = Column(Boolean, default=True)


class ConversationHistory(Base):
    __tablename__ = "conversation_history"

    id = Column(Integer, primary_key=True)
    chat_id = Column(String, index=True, nullable=False)
    role = Column(String, nullable=False)
    content = Column(Text, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow, index=True)


def create_tables():
    Base.metadata.create_all(bind=engine)