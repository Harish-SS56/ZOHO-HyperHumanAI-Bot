from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import List

from database import get_db
from models import Commitment
from schemas import TaskRead
from task_engine import TaskEngine
from utils.security import get_current_user_token

router = APIRouter(prefix="/api", dependencies=[Depends(get_current_user_token)])

@router.get("/{user_id}/tasks", response_model=List[TaskRead])
async def get_tasks(user_id: str, db: AsyncSession = Depends(get_db)):
    engine = TaskEngine(db)
    return await engine.list_open_commitments(user_id)

@router.post("/tasks/{task_id}/done")
async def mark_task_done(task_id: int, db: AsyncSession = Depends(get_db)):
    engine = TaskEngine(db)
    await engine.mark_commitment_done(task_id)
    return {"status": "done"}
