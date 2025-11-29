from sqlalchemy import Column, Integer, String, Boolean, DateTime, JSON, Text, ForeignKey
from sqlalchemy.sql import func
from database import Base

class Workflow(Base):
    __tablename__ = "workflows"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String(255), ForeignKey("users.id"), index=True)
    name = Column(String(255))
    trigger_type = Column(String(50)) # good_bad, task, mention, time
    action_type = Column(String(50)) # create_task, send_dm, auto_draft, escalate
    severity_threshold = Column(Integer, nullable=True) # For good_bad trigger
    parameters = Column(JSON, default={}) # Extra params like specific keywords or target user
    enabled = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
