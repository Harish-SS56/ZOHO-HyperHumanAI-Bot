from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, desc
from datetime import datetime
from models import Message, MemoryEvent
from typing import List
from utils.logger import logger

class MemoryEngine:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_recent_context(self, user_id: str, chat_id: str, limit: int = 10) -> List[str]:
        """
        Retrieve recent messages formatted for LLM context.
        """
        stmt = select(Message).where(
            Message.user_id == user_id,
            Message.chat_id == chat_id
        ).order_by(Message.timestamp.desc()).limit(limit)
        
        result = await self.db.execute(stmt)
        messages = result.scalars().all()
        
        # Reverse to chronological order
        formatted = []
        for msg in reversed(messages):
            formatted.append(f"[{msg.timestamp}] {msg.sender_id}: {msg.content}")
            
        return formatted

    async def store_message(self, user_id: str, sender_id: str, chat_id: str, content: str, timestamp: datetime):
        msg = Message(
            user_id=user_id,
            sender_id=sender_id,
            chat_id=chat_id,
            text=content,
            content=content,
            timestamp=timestamp
        )
        self.db.add(msg)
        await self.db.commit()

    async def append_memory_event(self, user_id: str, event_type: str, payload: dict):
        event = MemoryEvent(
            user_id=user_id,
            event_type=event_type,
            payload=payload
        )
        self.db.add(event)
        await self.db.commit()
