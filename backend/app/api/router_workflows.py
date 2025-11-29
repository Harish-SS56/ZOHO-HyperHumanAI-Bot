from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete
from typing import List

from database import get_db
from app.models.workflow import Workflow
from app.schemas.workflow import WorkflowCreate, WorkflowRead, WorkflowUpdate
from utils.security import get_current_user_token

router = APIRouter(prefix="/api", dependencies=[Depends(get_current_user_token)])

@router.get("/{user_id}/workflows", response_model=List[WorkflowRead])
async def get_workflows(user_id: str, db: AsyncSession = Depends(get_db)):
    stmt = select(Workflow).where(Workflow.user_id == user_id)
    result = await db.execute(stmt)
    return result.scalars().all()

@router.post("/{user_id}/workflows", response_model=WorkflowRead)
async def create_workflow(user_id: str, workflow: WorkflowCreate, db: AsyncSession = Depends(get_db)):
    db_workflow = Workflow(user_id=user_id, **workflow.dict())
    db.add(db_workflow)
    await db.commit()
    await db.refresh(db_workflow)
    return db_workflow

@router.put("/workflows/{workflow_id}", response_model=WorkflowRead)
async def update_workflow(workflow_id: int, workflow: WorkflowUpdate, db: AsyncSession = Depends(get_db)):
    stmt = select(Workflow).where(Workflow.id == workflow_id)
    result = await db.execute(stmt)
    db_workflow = result.scalar_one_or_none()
    
    if not db_workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
        
    for key, value in workflow.dict(exclude_unset=True).items():
        setattr(db_workflow, key, value)
        
    await db.commit()
    await db.refresh(db_workflow)
    return db_workflow

@router.delete("/workflows/{workflow_id}")
async def delete_workflow(workflow_id: int, db: AsyncSession = Depends(get_db)):
    stmt = select(Workflow).where(Workflow.id == workflow_id)
    result = await db.execute(stmt)
    db_workflow = result.scalar_one_or_none()
    
    if not db_workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
        
    await db.delete(db_workflow)
    await db.commit()
    return {"status": "deleted"}
