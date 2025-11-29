from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models.workflow import Workflow
from app.core.good_bad_engine import SentimentResult
from app.core.mention_engine import MentionResult
from app.core.context_engine import ContextMetadata
import logging

logger = logging.getLogger(__name__)

class WorkflowEngine:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def evaluate(self, 
                      user_id: str, 
                      text: str, 
                      sentiment: SentimentResult, 
                      mention: MentionResult,
                      context: ContextMetadata):
        
        # Fetch active workflows for user
        stmt = select(Workflow).where(
            Workflow.user_id == user_id,
            Workflow.enabled == True
        )
        result = await self.db.execute(stmt)
        workflows = result.scalars().all()
        
        actions_to_take = []
        
        for wf in workflows:
            triggered = False
            
            # 1. Good/Bad Trigger
            if wf.trigger_type == "good_bad":
                if sentiment.classification == "BAD" and wf.parameters.get("trigger_on") == "BAD":
                    if sentiment.severity_score >= (wf.severity_threshold or 0):
                        triggered = True
                elif sentiment.classification == "GOOD" and wf.parameters.get("trigger_on") == "GOOD":
                    triggered = True
                    
            # 2. Mention Trigger
            elif wf.trigger_type == "mention":
                if wf.parameters.get("mention_type") == "bot" and mention.directed_to_bot:
                    triggered = True
                elif wf.parameters.get("mention_type") == "assignment" and mention.assignment_detected:
                    triggered = True
                    
            # 3. Task Trigger
            elif wf.trigger_type == "task":
                if context.message_type == "task":
                    triggered = True
            
            if triggered:
                logger.info(f"Workflow {wf.name} triggered! Action: {wf.action_type}")
                actions_to_take.append({
                    "action": wf.action_type,
                    "params": wf.parameters,
                    "workflow_id": wf.id
                })
                
        return actions_to_take
