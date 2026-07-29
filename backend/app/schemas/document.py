from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel


class DocumentBase(BaseModel):
    student_id: UUID
    document_type: str
    file_name: str
    file_url: str
    file_size: Optional[str] = None


class DocumentCreate(DocumentBase):
    school_id: UUID


class DocumentResponse(DocumentBase):
    id: UUID
    school_id: UUID
    is_active: bool
    created_at: datetime

    model_config = {"from_attributes": True}
