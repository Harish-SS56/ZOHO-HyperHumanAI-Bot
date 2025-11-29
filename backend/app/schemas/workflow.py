from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import datetime

class WorkflowBase(BaseModel):
    name: str
    trigger_type: str
    action_type: str
    severity_threshold: Optional[int] = None
    parameters: Dict[str, Any] = {}
    enabled: bool = True

class WorkflowCreate(WorkflowBase):
    pass

class WorkflowUpdate(WorkflowBase):
    name: Optional[str] = None
    trigger_type: Optional[str] = None
    action_type: Optional[str] = None

class WorkflowRead(WorkflowBase):
    id: int
    user_id: str
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
