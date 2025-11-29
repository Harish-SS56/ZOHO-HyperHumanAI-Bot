import json
import re
from datetime import datetime, timedelta
from schemas import LLMDecision, Decision, PersonaData, CommitmentDetails
from utils.logger import logger

def parse_llm_json(raw_text: str) -> LLMDecision:
    """
    Robustly parse JSON from LLM output.
    """
    try:
        # Try direct parse
        data = json.loads(raw_text)
        return LLMDecision(**data)
    except json.JSONDecodeError:
        # Try to find JSON block ```json ... ``` or just { ... }
        match = re.search(r'\{.*\}', raw_text, re.DOTALL)
        if match:
            try:
                data = json.loads(match.group(0))
                return LLMDecision(**data)
            except:
                pass
        
        logger.warning(f"Failed to parse LLM JSON: {raw_text}")
        # Fallback
        return LLMDecision(
            intent="Other",
            action="ask_clarifying",
            confidence=0.0,
            reply="I'm not sure how to handle this. Could you clarify?",
            commitment=None
        )

def make_decision(
    llm_decision: LLMDecision,
    persona: PersonaData,
    sender_email: str,
    message_content: str
) -> Decision:
    
    action = llm_decision.action
    auto_send = False
    escalate = False
    
    # 1. Check Escalation Rules
    if sender_email in persona.escalate_from:
        action = "escalate_to_user"
        escalate = True
    
    for word in persona.escalate_words:
        if word.lower() in message_content.lower():
            action = "escalate_to_user"
            escalate = True
            break
            
    # 2. Check DND
    if persona.dnd:
        if action == "reply_directly":
            action = "schedule_reply" # Or just hold it
        if action == "create_task":
            pass # Tasks are fine in DND
        if not escalate:
            # If not urgent/escalated, don't auto-send replies in DND usually, 
            # but here we might just queue them.
            auto_send = False

    # 3. Auto-reply logic
    if action == "reply_directly":
        if "auto_reply" in persona.allowed_actions:
            if llm_decision.confidence >= 0.8: # Threshold
                if llm_decision.reply and len(llm_decision.reply) <= persona.auto_reply_max_length:
                    auto_send = True
    
    # 4. Task logic
    create_commitment = None
    if action == "create_task" and llm_decision.commitment:
        create_commitment = llm_decision.commitment
    
    return Decision(
        action=action,
        auto_send=auto_send,
        reply=llm_decision.reply,
        create_commitment=create_commitment,
        escalate=escalate
    )
