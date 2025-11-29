from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime

# --- Webhook Schemas ---
class WebhookPayload(BaseModel):
    # Adjust based on actual Zoho Cliq payload structure
    # This is a generic approximation based on requirements
    text: str = Field(..., alias="text")
    sender_email: str = Field(..., alias="sender_email")
    sender_id: str = Field(..., alias="sender_id")
    chat_id: str = Field(..., alias="chat_id")
    timestamp: int = Field(..., alias="timestamp") # milliseconds
    target_user_id: str = Field(..., alias="target_user_id") # The owner
    
    class Config:
        extra = "ignore"

# --- Persona Schemas ---
class PersonaData(BaseModel):
    tone: str = "casual"
    allowed_actions: List[str] = ["auto_reply", "create_task"]
    escalate_from: List[str] = []
    escalate_words: List[str] = ["urgent", "asap"]
    auto_reply_max_length: int = 400
    dnd: bool = False

class PersonaUpdate(BaseModel):
    persona: PersonaData
    opt_in: bool

class PersonaSettings(BaseModel):
    user_id: str
    persona: PersonaData
    opt_in: bool

# --- LLM Output Schema ---
class CommitmentDetails(BaseModel):
    text: str
    due: Optional[str] = None # ISO8601 string

class LLMDecision(BaseModel):
    intent: str # Task | Question | FYI | Personal | Other
    action: str # reply_directly | ask_clarifying | escalate_to_user | create_task | schedule_reply | decline
    confidence: float
    reply: Optional[str] = None
    commitment: Optional[CommitmentDetails] = None

# --- Internal Decision Schema ---
class Decision(BaseModel):
    action: str
    auto_send: bool
    reply: Optional[str] = None
    create_commitment: Optional[CommitmentDetails] = None
    schedule_at: Optional[datetime] = None
    escalate: bool = False

# --- API Response Schemas ---
class DraftRead(BaseModel):
    id: int
    chat_id: str
    reply_text: str
    created_at: datetime
    status: str

    class Config:
        from_attributes = True

class TaskCreate(BaseModel):
    text: str
    due_date: Optional[datetime] = None

class TaskRead(BaseModel):
    id: int
    text: str
    due_date: Optional[datetime]
    status: str
    created_at: datetime

    class Config:
        from_attributes = True

# Aliases for backward compatibility if needed
ZohoWebhookPayload = WebhookPayload
PersonaResponse = PersonaSettings
DraftResponse = DraftRead
CommitmentResponse = TaskRead
