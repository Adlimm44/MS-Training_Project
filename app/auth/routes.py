from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.auth.db import get_db
from app.auth import services
from app.auth.model import RegisterRequest, LoginRequest

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/register")
async def register(request: RegisterRequest, db: AsyncSession = Depends(get_db)):
    user = await services.register_user(
        db=db,
        full_name=request.full_name,
        email=request.email,
        password=request.password,
        role=request.role,
        department=request.department
    )
    if not user:
        raise HTTPException(status_code=400, detail="Email already registered")
    return {"message": "User registered successfully", "email": user.email, "role": user.role}

@router.post("/login")
async def login(request: LoginRequest, db: AsyncSession = Depends(get_db)):
    result = await services.login_user(
        db=db,
        email=request.email,
        password=request.password
    )
    if not result:
        raise HTTPException(status_code=401, detail="Invalid email or password")
    return result