from sqlalchemy import Column, Integer, String, Date, Enum, ForeignKey, Text
from sqlalchemy.orm import relationship
from app.auth.db import Base
from pydantic import BaseModel
from datetime import date
import enum

class LeaveTypeEnum(str, enum.Enum):
    annual = "annual"
    medical = "medical"
    emergency = "emergency"

class LeaveStatusEnum(str, enum.Enum):
    pending = "pending"
    approved = "approved"
    rejected = "rejected"
    cancelled = "cancelled"

class LeaveRequest(Base):
    __tablename__ = "leave_requests"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    leave_type = Column(Enum(LeaveTypeEnum), nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    reason = Column(Text, nullable=True)
    status = Column(Enum(LeaveStatusEnum), default=LeaveStatusEnum.pending, nullable=False)
    manager_comment = Column(Text, nullable=True)

    user = relationship("User", backref="leave_requests")

class LeaveRequestBody(BaseModel):
    leave_type: str
    start_date: date
    end_date: date
    reason: str