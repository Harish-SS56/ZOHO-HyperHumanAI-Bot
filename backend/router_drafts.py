from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List
from database import get_db
from models import Draft
from schemas import DraftRead
from utils.security import get_current_user_token
from utils.zoho import send_message_to_cliq

router = APIRouter(prefix="/api", dependencies=[Depends(get_current_user_token)])

@router.get("/{user_id}/drafts", response_model=List[DraftRead])
async def get_drafts(user_id: str, db: AsyncSession = Depends(get_db)):
    stmt = select(Draft).where(
        Draft.user_id == user_id,
        Draft.status == "pending"
    ).order_by(Draft.created_at.desc())
    result = await db.execute(stmt)
    return result.scalars().all()

@router.post("/drafts/{draft_id}/approve")
async def approve_draft(draft_id: int, db: AsyncSession = Depends(get_db)):
    stmt = select(Draft).where(Draft.id == draft_id)
    result = await db.execute(stmt)
    draft = result.scalar_one_or_none()
    
    if not draft:
        raise HTTPException(status_code=404, detail="Draft not found")
        
    if draft.status != "pending":
        raise HTTPException(status_code=400, detail="Draft already processed")
        
    # Send to Zoho
    await send_message_to_cliq(draft.chat_id, draft.reply_text)
    
    draft.status = "sent"
    await db.commit()
    
    return {"status": "approved"}
