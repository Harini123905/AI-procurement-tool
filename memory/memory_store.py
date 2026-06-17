from sqlalchemy import create_engine, Column, String, Text, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
from config import DATABASE_URL

# Database setup
engine = create_engine(DATABASE_URL)
Base = declarative_base()
SessionLocal = sessionmaker(bind=engine)

# Table structure
class Conversation(Base):
    __tablename__ = "conversations"
    
    id = Column(String, primary_key=True)
    session_id = Column(String)
    role = Column(String)        # "user" or "assistant"
    message = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

# Create table
Base.metadata.create_all(engine)

def save_message(session_id: str, role: str, message: str):
    """Save message to database"""
    db = SessionLocal()
    try:
        import uuid
        conv = Conversation(
            id=str(uuid.uuid4()),
            session_id=session_id,
            role=role,
            message=message
        )
        db.add(conv)
        db.commit()
    finally:
        db.close()

def get_history(session_id: str, limit: int = 10):
    """Get conversation history"""
    db = SessionLocal()
    try:
        history = db.query(Conversation)\
            .filter(Conversation.session_id == session_id)\
            .order_by(Conversation.created_at)\
            .limit(limit)\
            .all()
        
        return [
            {
                "role": h.role,
                "message": h.message
            }
            for h in history
        ]
    finally:
        db.close()

def clear_history(session_id: str):
    """Clear conversation history"""
    db = SessionLocal()
    try:
        db.query(Conversation)\
            .filter(Conversation.session_id == session_id)\
            .delete()
        db.commit()
    finally:
        db.close()