from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, JSON, Text
from sqlalchemy.sql import func
from database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(String(255), primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True)
    is_active = Column(Boolean, default=True)

class Persona(Base):
    __tablename__ = "personas"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String(255), ForeignKey("users.id"), unique=True)
    tone = Column(String(50), default="casual")
    allowed_actions = Column(JSON, default=["auto_reply", "create_task"])
    escalate_from = Column(JSON, default=[])
    escalate_words = Column(JSON, default=["urgent", "asap"])
    auto_reply_max_length = Column(Integer, default=400)
    dnd = Column(Boolean, default=False)
    persona_data = Column(JSON, default={})  # Store persona settings as JSON
    opt_in = Column(Boolean, default=False)

class Message(Base):
    __tablename__ = "messages"
    id = Column(Integer, primary_key=True, index=True)
    chat_id = Column(String(255), index=True)
    sender_id = Column(String(255))
    text = Column(Text)
    content = Column(Text)  # Alias for text field used by memory_engine
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
    analysis = Column(JSON, nullable=True) # Store LLM analysis
    user_id = Column(String(255), ForeignKey("users.id"))

class MemoryEvent(Base):
    __tablename__ = "memory_events"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String(255), ForeignKey("users.id"))
    event_type = Column(String(50)) # fact, preference, relationship
    content = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Commitment(Base):
    __tablename__ = "commitments"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String(255), ForeignKey("users.id"))
    text = Column(String(500))
    due_date = Column(DateTime(timezone=True), nullable=True)
    status = Column(String(50), default="open") # open, done, pending
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    origin_message = Column(JSON, nullable=True)

class Draft(Base):
    __tablename__ = "drafts"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String(255), ForeignKey("users.id"))
    chat_id = Column(String(255))
    reply_text = Column(Text)
    origin_message = Column(JSON, nullable=True)
    status = Column(String(50), default="pending") # pending, approved, rejected, sent
    created_at = Column(DateTime(timezone=True), server_default=func.now())
