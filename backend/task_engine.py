from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from datetime import datetime
from typing import Optional
from models import Commitment
from schemas import TaskCreate
from utils.logger import logger

class TaskEngine:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_commitment(self, user_id: str, text: str, due_date: Optional[datetime], origin_message: dict):
        commitment = Commitment(
            user_id=user_id,
            text=text,
            due_date=due_date,
            origin_message=origin_message,
            status="open"
        )
        self.db.add(commitment)
        await self.db.commit()
        await self.db.refresh(commitment)
        return commitment

    async def list_open_commitments(self, user_id: str):
        stmt = select(Commitment).where(
            Commitment.user_id == user_id,
            Commitment.status == "open"
        ).order_by(Commitment.created_at.desc())
        result = await self.db.execute(stmt)
        return result.scalars().all()

    async def mark_commitment_done(self, commitment_id: int):
        stmt = update(Commitment).where(Commitment.id == commitment_id).values(status="done")
        await self.db.execute(stmt)
        await self.db.commit()
