from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.auth.model import User
from app.employee.model import LeaveRequest
from datetime import date
import asyncio

async def get_all_employees(db: AsyncSession):
    result = await db.execute(select(User))
    return result.scalars().all()

async def get_all_leaves(db: AsyncSession):
    result = await db.execute(select(LeaveRequest))
    return result.scalars().all()

async def get_on_leave_today(db: AsyncSession):
    today = date.today()
    result = await db.execute(
        select(LeaveRequest).where(
            LeaveRequest.start_date <= today,
            LeaveRequest.end_date >= today,
            LeaveRequest.status == "approved"
        )
    )
    return result.scalars().all() 

# Simulate blocking scenario - heavy report generation
async def generate_report(db: AsyncSession):
    print(">>> Background report started — sleeping 15s (non-blocking)")
    await asyncio.sleep(15)
    result = await db.execute(select(LeaveRequest))
    leaves = result.scalars().all()
    print(f">>> Background report complete — total leaves: {len(leaves)}")