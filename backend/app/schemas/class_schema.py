from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel


class ClassBase(BaseModel):
    name: str
    days: Optional[str] = None
    schedule: Optional[str] = None
    max_students: int = 30


class ClassCreate(ClassBase):
    school_id: UUID
    category_id: Optional[UUID] = None
    teacher_id: Optional[UUID] = None


class ClassUpdate(BaseModel):
    name: Optional[str] = None
    days: Optional[str] = None
    schedule: Optional[str] = None
    max_students: Optional[int] = None
    category_id: Optional[UUID] = None
    teacher_id: Optional[UUID] = None
    is_active: Optional[bool] = None


class ClassResponse(ClassBase):
    id: UUID
    school_id: UUID
    category_id: Optional[UUID] = None
    teacher_id: Optional[UUID] = None
    is_active: bool
    created_at: datetime
    updated_at: datetime
    current_students: int = 0

    model_config = {"from_attributes": True}
