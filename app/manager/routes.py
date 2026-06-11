from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.manager.db import get_db
from app.manager.model import StatusUpdate
from app.manager.utils import get_current_manager
from app.manager import services

router = APIRouter(prefix="/manager", tags=["Manager"])

@router.get("/leaves")
async def get_pending_leaves(db: AsyncSession = Depends(get_db), current_user: dict = Depends(get_current_manager)):
    leaves = await services.get_all_pending_leaves(db=db)
    return leaves

@router.put("/leave/{leave_id}")
async def update_leave(leave_id: int, body: StatusUpdate, db: AsyncSession = Depends(get_db), current_user: dict = Depends(get_current_manager)):
    leave = await services.update_leave_status(db=db, leave_id=leave_id, status=body.status, comment=body.comment)
    if not leave:
        raise HTTPException(status_code=404, detail="Leave request not found")
    return {"message": f"Leave {body.status} successfully", "leave_id": leave.id}