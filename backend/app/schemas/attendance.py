from datetime import datetime, date
from typing import Optional
from uuid import UUID

from pydantic import BaseModel


class AttendanceBase(BaseModel):
    student_id: UUID
    class_id: UUID
    date: date
    status: str = "present"
    justification: Optional[str] = None


class AttendanceCreate(AttendanceBase):
    school_id: UUID


class AttendanceUpdate(BaseModel):
    status: Optional[str] = None
    justification: Optional[str] = None


class AttendanceResponse(AttendanceBase):
    id: UUID
    school_id: UUID
    created_at: datetime

    model_config = {"from_attributes": True}
