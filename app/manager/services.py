from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.employee.model import LeaveRequest

async def get_all_pending_leaves(db: AsyncSession):
    result = await db.execute(select(LeaveRequest).where(LeaveRequest.status == "pending"))
    return result.scalars().all()

async def update_leave_status(db: AsyncSession, leave_id: int, status: str, comment: str):
    result = await db.execute(select(LeaveRequest).where(LeaveRequest.id == leave_id))
    leave = result.scalar_one_or_none()
    if not leave:
        return None
    leave.status = status
    leave.manager_comment = comment
    await db.commit()
    await db.refresh(leave)
    return leave