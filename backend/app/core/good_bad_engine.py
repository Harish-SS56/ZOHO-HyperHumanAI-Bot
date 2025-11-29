from pydantic import BaseModel
from typing import Literal

class SentimentResult(BaseModel):
    classification: Literal["GOOD", "BAD", "NEUTRAL"]
    severity_score: int # 0-10
    tone: str

class GoodBadEngine:
    def __init__(self):
        self.bad_keywords = ["fail", "error", "bug", "broken", "down", "crash", "stupid", "hate", "slow", "terrible"]
        self.good_keywords = ["great", "awesome", "thanks", "good", "fixed", "working", "love", "fast", "nice"]
        
    def analyze(self, text: str) -> SentimentResult:
        text_lower = text.lower()
        
        # Simple keyword based for now, can be upgraded to LLM or NLTK
        bad_count = sum(1 for w in self.bad_keywords if w in text_lower)
        good_count = sum(1 for w in self.good_keywords if w in text_lower)
        
        classification = "NEUTRAL"
        severity = 0
        
        if bad_count > good_count:
            classification = "BAD"
            severity = min(10, bad_count * 2)
        elif good_count > bad_count:
            classification = "GOOD"
            severity = min(10, good_count * 2)
            
        return SentimentResult(
            classification=classification,
            severity_score=severity,
            tone="emotional" if severity > 5 else "factual"
        )
