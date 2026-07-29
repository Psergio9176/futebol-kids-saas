from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel


class CategoryBase(BaseModel):
    name: str
    description: Optional[str] = None
    min_age: Optional[str] = None
    max_age: Optional[str] = None


class CategoryCreate(CategoryBase):
    school_id: UUID


class CategoryUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    min_age: Optional[str] = None
    max_age: Optional[str] = None
    is_active: Optional[bool] = None


class CategoryResponse(CategoryBase):
    id: UUID
    school_id: UUID
    is_active: bool
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
