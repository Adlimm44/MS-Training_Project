from app.auth.model import User, RoleEnum
from app.employee.model import LeaveRequest, LeaveStatusEnum
from pydantic import BaseModel

__all__ = ["User", "RoleEnum", "LeaveRequest", "LeaveStatusEnum"]

class StatusUpdate(BaseModel):
    status: str
    comment: str
