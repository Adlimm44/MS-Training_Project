from sqlalchemy import Column, Integer, String, Enum
from app.auth.db import Base
from pydantic import BaseModel
from typing import Optional
import enum

class RoleEnum(str, enum.Enum):
    employee = "employee"
    manager = "manager"
    hr = "hr"

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(Enum(RoleEnum), default=RoleEnum.employee, nullable=False)
    department = Column(String, nullable=True)

class RegisterRequest(BaseModel):
    full_name: str
    email: str
    password: str
    role: str
    department: Optional[str] = None

class LoginRequest(BaseModel):
    email: str
    password: str