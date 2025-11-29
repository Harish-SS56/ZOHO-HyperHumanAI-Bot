from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from database import get_db
from models import User, Persona
from schemas import PersonaSettings, PersonaUpdate, PersonaData
from utils.security import get_current_user_token

router = APIRouter(prefix="/api", dependencies=[Depends(get_current_user_token)])

@router.get("/{user_id}/persona", response_model=PersonaSettings)
async def get_persona(user_id: str, db: AsyncSession = Depends(get_db)):
    stmt = select(Persona).where(Persona.user_id == user_id)
    result = await db.execute(stmt)
    persona = result.scalar_one_or_none()
    
    if not persona:
        raise HTTPException(status_code=404, detail="Persona not found")
    
    # Convert stored JSON to PersonaData model
    persona_data = PersonaData(**(persona.persona_data or {}))
        
    return PersonaSettings(
        user_id=persona.user_id,
        persona=persona_data,
        opt_in=persona.opt_in
    )

@router.post("/{user_id}/persona", response_model=PersonaSettings)
async def update_persona(user_id: str, update: PersonaUpdate, db: AsyncSession = Depends(get_db)):
    # Ensure user exists
    user_stmt = select(User).where(User.id == user_id)
    user_res = await db.execute(user_stmt)
    if not user_res.scalar_one_or_none():
        new_user = User(id=user_id, email=f"{user_id}@example.com")
        db.add(new_user)
        await db.commit()

    stmt = select(Persona).where(Persona.user_id == user_id)
    result = await db.execute(stmt)
    persona = result.scalar_one_or_none()
    
    if not persona:
        persona = Persona(user_id=user_id)
        db.add(persona)
    
    persona.persona_data = update.persona.dict()
    persona.opt_in = update.opt_in
    
    await db.commit()
    await db.refresh(persona)
    
    # Convert stored JSON to PersonaData model
    persona_data = PersonaData(**(persona.persona_data or {}))
    
    return PersonaSettings(
        user_id=persona.user_id,
        persona=persona_data,
        opt_in=persona.opt_in
    )
