from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.auth.utils import decode_access_token
from app.auth.model import User
from app.employee.db import get_db
from datetime import date

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

async def get_current_employee(token: str = Depends(oauth2_scheme), db: AsyncSession = Depends(get_db)):
    payload = decode_access_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid token")
    result = await db.execute(select(User).where(User.email == payload["sub"]))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

def calculate_leave_days(start_date: date, end_date: date) -> int:
    return (end_date - start_date).days + 1
