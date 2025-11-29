from pydantic import BaseModel
from typing import List, Optional

class MentionResult(BaseModel):
    directed_to_user: bool
    directed_to_bot: bool
    assignment_detected: bool
    assignee: Optional[str] = None

class MentionEngine:
    def __init__(self, user_name: str = "gopal", bot_name: str = "bot"):
        self.user_name = user_name.lower()
        self.bot_name = bot_name.lower()
        self.assignment_phrases = ["assign to", "can you do", "please handle", "take care of"]

    def analyze(self, text: str) -> MentionResult:
        text_lower = text.lower()
        
        directed_to_user = f"@{self.user_name}" in text_lower or self.user_name in text_lower
        directed_to_bot = f"@{self.bot_name}" in text_lower or self.bot_name in text_lower
        
        assignment_detected = False
        assignee = None
        
        for phrase in self.assignment_phrases:
            if phrase in text_lower:
                assignment_detected = True
                # Try to find who it is assigned to
                if directed_to_user:
                    assignee = self.user_name
                elif directed_to_bot:
                    assignee = self.bot_name
                break
                
        return MentionResult(
            directed_to_user=directed_to_user,
            directed_to_bot=directed_to_bot,
            assignment_detected=assignment_detected,
            assignee=assignee
        )
