import re
from typing import List, Dict, Any
from pydantic import BaseModel

class ContextMetadata(BaseModel):
    urgency_level: str # LOW, MEDIUM, HIGH, CRITICAL
    message_type: str # question, update, task, alert, other
    sentiment_hint: str # positive, negative, neutral
    referenced_tasks: List[str]
    referenced_people: List[str]
    entities: Dict[str, List[str]]

class ContextEngine:
    def __init__(self):
        self.urgency_keywords = {
            "CRITICAL": ["asap", "emergency", "fatal", "production down", "urgent", "immediately"],
            "HIGH": ["deadline", "important", "priority", "soon"],
            "MEDIUM": ["review", "check", "update"],
            "LOW": ["fyi", "btw", "later"]
        }
        
    def analyze(self, text: str, sender_id: str) -> ContextMetadata:
        text_lower = text.lower()
        
        # 1. Detect Urgency
        urgency = "LOW"
        for level, keywords in self.urgency_keywords.items():
            if any(k in text_lower for k in keywords):
                urgency = level
                break
                
        # 2. Detect Message Type
        msg_type = "other"
        if "?" in text:
            msg_type = "question"
        elif any(w in text_lower for w in ["task", "todo", "assign", "please"]):
            msg_type = "task"
        elif any(w in text_lower for w in ["alert", "error", "fail", "warning"]):
            msg_type = "alert"
        elif any(w in text_lower for w in ["update", "status", "report"]):
            msg_type = "update"
            
        # 3. Extract Entities (Simple Regex for now)
        # Mentions @user
        people = re.findall(r'@(\w+)', text)
        # Task refs #123
        tasks = re.findall(r'#(\d+)', text)
        
        return ContextMetadata(
            urgency_level=urgency,
            message_type=msg_type,
            sentiment_hint="neutral", # Placeholder, will be filled by GoodBadEngine
            referenced_tasks=tasks,
            referenced_people=people,
            entities={
                "people": people,
                "dates": [], # TODO: Add date extraction
                "places": []
            }
        )
