from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.auth.model import User
from app.auth.utils import hash_password, verify_password, create_access_token

async def register_user(db: AsyncSession, full_name: str, email: str, password: str, role: str, department: str):
    # Check if email already exists
    result = await db.execute(select(User).where(User.email == email))
    existing_user = result.scalar_one_or_none()
    if existing_user:
        return None

    new_user = User(
        full_name=full_name,
        email=email,
        hashed_password=hash_password(password),
        role=role,
        department=department
    )
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    return new_user

async def login_user(db: AsyncSession, email: str, password: str):
    result = await db.execute(select(User).where(User.email == email))
    user = result.scalar_one_or_none()
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    token = create_access_token(data={"sub": user.email, "role": user.role})
    return {"access_token": token, "token_type": "bearer"}