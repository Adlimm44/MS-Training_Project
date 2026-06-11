from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.employee.db import get_db
from app.employee.model import LeaveRequestBody
from app.employee.utils import get_current_employee
from app.auth.model import User
from app.employee import services

router = APIRouter(prefix="/employee", tags=["Employee"])

@router.post("/leave")
async def apply_leave(body: LeaveRequestBody, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_employee)):
    leave = await services.create_leave_request(
        db=db,
        user_id=current_user.id,
        leave_type=body.leave_type,
        start_date=body.start_date,
        end_date=body.end_date,
        reason=body.reason
    )
    return {"message": "Leave request submitted", "leave_id": leave.id}

@router.get("/leave")
async def my_leaves(db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_employee)):
    leaves = await services.get_my_leaves(db=db, user_id=current_user.id)
    return leaves

@router.put("/leave/{leave_id}")
async def update_leave(leave_id: int, body: LeaveRequestBody, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_employee)):
    result = await services.update_leave(
        db=db,
        leave_id=leave_id,
        user_id=current_user.id,
        leave_type=body.leave_type,
        start_date=body.start_date,
        end_date=body.end_date,
        reason=body.reason
    )
    if result is None:
        raise HTTPException(status_code=404, detail="Leave request not found")
    if result is False:
        raise HTTPException(status_code=400, detail="Only pending leaves can be updated")
    return {"message": "Leave request updated", "leave_id": result.id}

@router.delete("/leave/{leave_id}")
async def cancel_leave(leave_id: int, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_employee)):
    result = await services.cancel_leave(db=db, leave_id=leave_id, user_id=current_user.id)
    if result is None:
        raise HTTPException(status_code=404, detail="Leave request not found")
    if result is False:
        raise HTTPException(status_code=400, detail="Only pending leaves can be cancelled")
    return {"message": "Leave request cancelled"}