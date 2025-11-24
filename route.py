# route.py
from fastapi import APIRouter , Depends, HTTPException, Query, status
from sqlmodel import select
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional
from database import get_session
from datetime import datetime
from model import Task, TaskCreate, TaskRead, TaskUpdate

router = APIRouter(prefix="/tasks", tags=["tasks"]) 

@router.post("/",response_model=TaskRead,status_code=status.HTTP_201_CREATED)
async def create_task(*,session:AsyncSession = Depends(get_session),task:TaskCreate):
    new_task = Task.from_orm(task)
    session.add(new_task)
    await session.commit()
    await session.refresh(new_task)
    return new_task 

@router.get("/{task_id}", response_model=TaskRead)
async def read_task(task_id:int, session:AsyncSession= Depends(get_session)):
    result = await session.execute(select(Task).where(Task.id == task_id))
    task = result.scalar_one_or_none()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.get("/", response_model=List[TaskRead])
async def list_tasks(session:AsyncSession = Depends(get_session),limit:int = Query(10, ge=1, le=100), offset:int = Query(0, ge=0) , search:Optional[str] = Query(None)):
    query = select(Task)
    if search:
        query = query.where(Task.title.ilike(f"%{search}%"))
    query = query.offset(offset).limit(limit).order_by(Task.created_at.desc())
    results = await session.execute(query)
    tasks = results.scalars().all()
    return tasks


@router.patch("/{task_id}", response_model=TaskRead)
async def update_task(task_id:int, task:TaskUpdate, session:AsyncSession = Depends(get_session)):
    result = await session.execute(select(Task).where(Task.id == task_id))
    existing_task = result.scalar_one_or_none()
    if not existing_task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    update_task = task.dict(exclude_unset=True)
    for key,value in update_task.items():
        setattr(existing_task,key,value)
    existing_task.updated_at = datetime.utcnow()
    session.add(existing_task)
    await session.commit()
    await session.refresh(existing_task)
    return existing_task

@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(task_id:int, session:AsyncSession = Depends(get_session)):
    result = await session.execute(select(Task).where(Task.id == task_id))
    task = result.scalar_one_or_none()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    await session.delete(task)
    await session.commit()
    return {"ok": True}

 
  
  