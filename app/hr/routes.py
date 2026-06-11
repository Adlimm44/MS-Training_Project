from fastapi import APIRouter, Depends, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from app.hr.db import get_db
from app.hr.utils import get_current_hr
from app.hr import services

router = APIRouter(prefix="/hr", tags=["HR"])

@router.get("/employees")
async def get_employees(db: AsyncSession = Depends(get_db), current_user: dict = Depends(get_current_hr)):
    employees = await services.get_all_employees(db=db)
    return employees

@router.get("/leaves")
async def get_all_leaves(db: AsyncSession = Depends(get_db), current_user: dict = Depends(get_current_hr)):
    leaves = await services.get_all_leaves(db=db)
    return leaves

@router.get("/on-leave-today")
async def on_leave_today(db: AsyncSession = Depends(get_db), current_user: dict = Depends(get_current_hr)):
    leaves = await services.get_on_leave_today(db=db)
    return leaves

@router.post("/generate-report")
async def generate_report(background_tasks: BackgroundTasks, db: AsyncSession = Depends(get_db), current_user: dict = Depends(get_current_hr)):
    background_tasks.add_task(services.generate_report, db)
    return {"message": "Report generation started in background, API is still responsive!"}