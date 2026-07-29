from datetime import datetime, date
from typing import Optional
from uuid import UUID

from pydantic import BaseModel


class StudentBase(BaseModel):
    full_name: str
    photo_url: Optional[str] = None
    birth_date: Optional[date] = None
    gender: Optional[str] = None
    cpf: Optional[str] = None
    rg: Optional[str] = None
    guardian_name: Optional[str] = None
    guardian_cpf: Optional[str] = None
    phone: Optional[str] = None
    whatsapp: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    enrollment_date: Optional[date] = None
    status: str = "active"
    observations: Optional[str] = None
    medical_certificate_url: Optional[str] = None


class StudentCreate(StudentBase):
    school_id: UUID
    category_id: Optional[UUID] = None
    teacher_id: Optional[UUID] = None
    class_id: Optional[UUID] = None


class StudentUpdate(BaseModel):
    full_name: Optional[str] = None
    photo_url: Optional[str] = None
    birth_date: Optional[date] = None
    gender: Optional[str] = None
    cpf: Optional[str] = None
    rg: Optional[str] = None
    guardian_name: Optional[str] = None
    guardian_cpf: Optional[str] = None
    phone: Optional[str] = None
    whatsapp: Optional[str] = None
    email: Optional[str] = None
    address: Optional[str] = None
    category_id: Optional[UUID] = None
    teacher_id: Optional[UUID] = None
    class_id: Optional[UUID] = None
    enrollment_date: Optional[date] = None
    status: Optional[str] = None
    observations: Optional[str] = None
    medical_certificate_url: Optional[str] = None
    is_active: Optional[bool] = None


class StudentResponse(StudentBase):
    id: UUID
    school_id: UUID
    category_id: Optional[UUID] = None
    teacher_id: Optional[UUID] = None
    class_id: Optional[UUID] = None
    is_active: bool
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class PaginatedStudentResponse(BaseModel):
    items: list[StudentResponse]
    total: int
    page: int
    per_page: int
    total_pages: int
