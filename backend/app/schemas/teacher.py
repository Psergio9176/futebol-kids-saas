from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel


class TeacherBase(BaseModel):
    full_name: str
    cpf: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    specialty: Optional[str] = None
    categories: Optional[str] = None


class TeacherCreate(TeacherBase):
    school_id: UUID


class TeacherUpdate(BaseModel):
    full_name: Optional[str] = None
    cpf: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    specialty: Optional[str] = None
    categories: Optional[str] = None
    is_active: Optional[bool] = None


class TeacherResponse(TeacherBase):
    id: UUID
    school_id: UUID
    is_active: bool
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class PaginatedTeacherResponse(BaseModel):
    items: list[TeacherResponse]
    total: int
    page: int
    per_page: int
    total_pages: int
