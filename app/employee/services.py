from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.employee.model import LeaveRequest, LeaveTypeEnum
from fastapi import HTTPException
from datetime import date

async def create_leave_request(db: AsyncSession, user_id: int, leave_type: str, start_date: date, end_date: date, reason: str):
    # Validate leave type
    if leave_type not in [e.value for e in LeaveTypeEnum]:
        raise HTTPException(status_code=422, detail=f"Invalid leave type. Must be one of: {[e.value for e in LeaveTypeEnum]}")
    
    # Validate dates
    if end_date < start_date:
        raise HTTPException(status_code=422, detail="End date cannot be before start date")

    leave = LeaveRequest(
        user_id=user_id,
        leave_type=leave_type,
        start_date=start_date,
        end_date=end_date,
        reason=reason
    )
    db.add(leave)
    await db.commit()
    await db.refresh(leave)
    return leave

async def get_my_leaves(db: AsyncSession, user_id: int):
    result = await db.execute(select(LeaveRequest).where(LeaveRequest.user_id == user_id))
    return result.scalars().all()

async def cancel_leave(db: AsyncSession, leave_id: int, user_id: int):
    result = await db.execute(select(LeaveRequest).where(LeaveRequest.id == leave_id, LeaveRequest.user_id == user_id))
    leave = result.scalar_one_or_none()
    if not leave:
        return None
    if leave.status != "pending":
        return False
    leave.status = "cancelled"
    await db.commit()
    await db.refresh(leave)
    return leave

async def update_leave(db: AsyncSession, leave_id: int, user_id: int, leave_type: str, start_date, end_date, reason: str):
    result = await db.execute(select(LeaveRequest).where(LeaveRequest.id == leave_id, LeaveRequest.user_id == user_id))
    leave = result.scalar_one_or_none()
    if not leave:
        return None
    if leave.status != "pending":
        return False
    leave.leave_type = leave_type
    leave.start_date = start_date
    leave.end_date = end_date
    leave.reason = reason
    await db.commit()
    await db.refresh(leave)
    return leave