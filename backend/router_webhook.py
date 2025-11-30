from fastapi import APIRouter, Request, HTTPException, BackgroundTasks, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from datetime import datetime
import json

from config import get_settings
from database import get_db
from schemas import WebhookPayload, LLMDecision, TaskCreate, PersonaData
from models import User, Persona, Message, Draft
from utils.security import verify_webhook_signature
from utils.zoho import send_message_to_cliq
from utils.logger import logger

from llm import get_llm_client, SYSTEM_PROMPT_TEMPLATE
from decision_engine import parse_llm_json, make_decision
from memory_engine import MemoryEngine
from task_engine import TaskEngine

router = APIRouter()

async def process_webhook_background(payload: WebhookPayload, db: AsyncSession):
    """
    Background task to process the message so webhook returns 200 OK fast.
    """
    try:
        user_id = payload.target_user_id
        
        # 1. Get or Create User & Persona
        stmt = select(Persona).where(Persona.user_id == user_id)
        result = await db.execute(stmt)
        persona_obj = result.scalar_one_or_none()
        
        if not persona_obj:
            # Create default if not exists
            # Ensure user exists first
            user_stmt = select(User).where(User.id == user_id)
            user_res = await db.execute(user_stmt)
            if not user_res.scalar_one_or_none():
                new_user = User(id=user_id, email=f"{user_id}@example.com") # Placeholder email
                db.add(new_user)
                await db.commit()
            
            persona_obj = Persona(user_id=user_id, persona_data={}, opt_in=False)
            db.add(persona_obj)
            await db.commit()
            await db.refresh(persona_obj)
        
        if not persona_obj.opt_in:
            logger.info(f"User {user_id} has not opted in. Ignoring.")
            return

        # 3. Get Context
        memory = MemoryEngine(db)
        # Convert timestamp ms to datetime
        ts = datetime.fromtimestamp(payload.timestamp / 1000.0)
        await memory.store_message(user_id, payload.sender_id, payload.chat_id, payload.text, ts)
        
        context_msgs = await memory.get_recent_context(user_id, payload.chat_id)
        context_str = "\n".join(context_msgs)

        # --- NEW ENGINES INTEGRATION ---
        from app.core.context_engine import ContextEngine
        from app.core.good_bad_engine import GoodBadEngine
        from app.core.mention_engine import MentionEngine
        from app.core.workflow_engine import WorkflowEngine

        # Analyze Context
        ctx_engine = ContextEngine()
        context_meta = ctx_engine.analyze(payload.text, payload.sender_id)
        
        # Analyze Sentiment
        gb_engine = GoodBadEngine()
        sentiment = gb_engine.analyze(payload.text)
        
        # Analyze Mentions
        mention_engine = MentionEngine(user_name=user_id) # TODO: Get real username
        mention_res = mention_engine.analyze(payload.text)
        
        # Run Workflows
        wf_engine = WorkflowEngine(db)
        wf_actions = await wf_engine.evaluate(user_id, payload.text, sentiment, mention_res, context_meta)
        
        # Execute Workflow Actions
        for action in wf_actions:
            if action["action"] == "create_task":
                task_engine = TaskEngine(db)
                await task_engine.create_commitment(user_id, f"Workflow Auto-Task: {payload.text[:50]}...", None, payload.dict())
            elif action["action"] == "auto_draft":
                # Will be handled by LLM logic below, but we can flag it
                pass
        
        # Enrich Prompt with New Insights
        enrichment = f"""
        [Analysis]
        Urgency: {context_meta.urgency_level}
        Type: {context_meta.message_type}
        Sentiment: {sentiment.classification} ({sentiment.severity_score}/10)
        Mentions: User={mention_res.directed_to_user}, Bot={mention_res.directed_to_bot}
        """
        
        # 4. Call LLM
        llm = get_llm_client()
        system_prompt = SYSTEM_PROMPT_TEMPLATE.format(
            user_name=user_id,
            persona_json=persona_obj.persona_data
        )
        user_prompt = f"Context:\n{context_str}\n{enrichment}\nIncoming Message:\n{payload.text}"
        
        llm_response_text = await llm.generate(user_prompt, system_prompt=system_prompt)
        llm_decision = parse_llm_json(llm_response_text)
        
        # 5. Make Decision
        # Merge defaults
        p_data = PersonaData(**(persona_obj.persona_data or {}))
        
        decision = make_decision(llm_decision, p_data, payload.sender_email, payload.text)
        
        logger.info(f"Decision for {user_id}: {decision.action} (Auto: {decision.auto_send})")
        
        # 6. Execute Action
        if decision.action == "reply_directly":
            if decision.auto_send and decision.reply:
                await send_message_to_cliq(payload.chat_id, decision.reply)
                # Log the reply as well?
            elif decision.reply:
                # Create Draft
                draft = Draft(
                    user_id=user_id,
                    chat_id=payload.chat_id,
                    origin_message=payload.dict(),
                    reply_text=decision.reply,
                    status="pending"
                )
                db.add(draft)
                await db.commit()
                
        elif decision.action == "create_task" and decision.create_commitment:
            task_engine = TaskEngine(db)
            due = None
            if decision.create_commitment.due:
                try:
                    due = datetime.fromisoformat(decision.create_commitment.due)
                except:
                    pass
            await task_engine.create_commitment(
                user_id, 
                decision.create_commitment.text, 
                due, 
                payload.dict()
            )
            
        elif decision.action == "escalate_to_user":
            # Notify user (could be a DM to the user or a special flag)
            # For now, we might just log or create a high-priority draft
            pass

    except Exception as e:
        logger.error(f"Error processing webhook: {e}", exc_info=True)

@router.post("/cliq/webhook")
async def webhook_endpoint(
    request: Request,
    background_tasks: BackgroundTasks,
    db: AsyncSession = Depends(get_db)
):
    # Verify secret
    secret = request.query_params.get("secret")
    settings = get_settings()
    if secret != settings.WEBHOOK_SECRET:
        logger.error(f"Invalid secret: {secret}")
        raise HTTPException(status_code=401, detail="Secret query parameter does not match")
    
    try:
        # Get raw body - Zoho sends message as string representation
        body = await request.body()
        body_str = body.decode('utf-8')
        logger.info(f"Raw webhook body: {body_str}")
        
        # Zoho Deluge sends msg.toString() which is like: {text=hello, sender={...}}
        # We need to convert this to proper JSON
        # For now, just extract the text using simple parsing
        data = {}
        
        # Try JSON first
        try:
            data = json.loads(body_str)
            logger.info(f"Parsed as JSON: {data}")
        except json.JSONDecodeError:
            # If not JSON, it's Zoho's Map.toString() format
            # Just extract the text field for now
            logger.info(f"Not JSON, treating as Zoho Map string")
            
            # Simple extraction: look for text= pattern
            import re
            text_match = re.search(r'text=([^,}]+)', body_str)
            if text_match:
                message_text = text_match.group(1).strip()
                data = {"text": message_text}
                logger.info(f"Extracted text: {message_text}")
            else:
                # Just use the whole body as the message
                data = {"text": body_str}
        
        logger.info(f"Final parsed data: {data}")
        
        # Extract fields from Zoho message format
        # Zoho sends: {"text": "...", "sender": {...}, "chat": {...}, etc}
        message_text = data.get("text", "")
        
        # Get sender info
        sender = data.get("sender", {})
        sender_id = sender.get("id", sender.get("zuid", "unknown"))
        sender_email = sender.get("email", f"{sender_id}@example.com")
        
        # Get chat info
        chat = data.get("chat", {})
        chat_id = chat.get("id", data.get("channel", {}).get("id", "unknown"))
        
        # Get timestamp
        timestamp = data.get("timestamp", data.get("time", int(datetime.now().timestamp() * 1000)))
        
        # Target user is the bot owner (you)
        target_user_id = "1001"
        
        # Create payload
        payload = WebhookPayload(
            text=message_text,
            sender_email=sender_email,
            sender_id=sender_id,
            chat_id=chat_id,
            timestamp=timestamp,
            target_user_id=target_user_id
        )
        
        logger.info(f"Processed webhook payload: {payload}")
        
        # Get persona to check DND setting
        user_id = payload.target_user_id
        stmt_persona = select(Persona).where(Persona.user_id == user_id)
        result_persona = await db.execute(stmt_persona)
        persona_obj = result_persona.scalar_one_or_none()
        
        if not persona_obj or not persona_obj.opt_in:
            return {"text": "Please enable your persona settings first!"}
        
        # Get LLM response quickly
        llm = get_llm_client()
        system_prompt = SYSTEM_PROMPT_TEMPLATE.format(
            user_name=user_id,
            persona_json=persona_obj.persona_data
        )
        
        llm_response = await llm.generate(message_text, system_prompt=system_prompt)
        
        # Parse to get reply
        try:
            llm_decision = parse_llm_json(llm_response)
            reply_text = llm_decision.reply or "I received your message!"
            logger.info(f"LLM Decision - Action: {llm_decision.action}, Intent: {llm_decision.intent}, Commitment: {llm_decision.commitment}")
        except Exception as e:
            logger.error(f"Failed to parse LLM response: {e}, Response: {llm_response[:500]}")
            llm_decision = None
            reply_text = llm_response[:200]  # Fallback
        
        # Check DND setting
        p_data = PersonaData(**(persona_obj.persona_data or {}))
        
        # Make decision
        if llm_decision:
            decision = make_decision(llm_decision, p_data, payload.sender_email, payload.text)
            logger.info(f"Decision made - Action: {decision.action}, Has commitment: {decision.create_commitment is not None}")
        else:
            from schemas import Decision
            decision = Decision(action="reply_directly", auto_send=not p_data.dnd, reply=reply_text)
        
        # Handle task creation SYNCHRONOUSLY (Vercel doesn't run background tasks reliably)
        # Use keyword detection since LLM JSON parsing is unreliable
        task_keywords = ["create a task", "create task", "remind me", "schedule", "follow up", "don't forget"]
        message_lower = message_text.lower()
        is_task_request = any(keyword in message_lower for keyword in task_keywords)
        
        if is_task_request:
            task_engine = TaskEngine(db)
            # Extract task text - use the full message
            task_text = message_text
            
            await task_engine.create_commitment(
                user_id, 
                task_text, 
                None,  # No due date parsing for simplicity
                payload.dict()
            )
            logger.info(f"Created task for {user_id}: {task_text}")
        
        # If DND is ON, create draft immediately (not in background)
        if p_data.dnd:
            draft = Draft(
                user_id=user_id,
                chat_id=payload.chat_id,
                origin_message=payload.dict(),
                reply_text=reply_text,
                status="pending"
            )
            db.add(draft)
            await db.commit()
            logger.info(f"Created draft for {user_id}")
            
            # Still process workflows/sentiment in background (optional)
            background_tasks.add_task(process_webhook_background, payload, db)
            
            return {"text": "✅ Message received! I'll review and respond soon."}
        else:
            # Still process workflows/sentiment in background
            background_tasks.add_task(process_webhook_background, payload, db)
            return {"text": reply_text}
        
    except Exception as e:
        logger.error(f"Webhook error: {e}", exc_info=True)
        return {"status": "error", "message": str(e)}
