from datetime import datetime, date
from typing import Optional
from uuid import UUID
from decimal import Decimal

from pydantic import BaseModel


class FinancialBase(BaseModel):
    student_id: UUID
    amount: Decimal
    due_date: date
    payment_date: Optional[date] = None
    status: str = "pending"
    observations: Optional[str] = None


class FinancialCreate(FinancialBase):
    school_id: UUID


class FinancialUpdate(BaseModel):
    amount: Optional[Decimal] = None
    due_date: Optional[date] = None
    payment_date: Optional[date] = None
    status: Optional[str] = None
    observations: Optional[str] = None


class FinancialResponse(FinancialBase):
    id: UUID
    school_id: UUID
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}


class FinancialDashboard(BaseModel):
    monthly_revenue: Decimal
    overdue_count: int
    pending_count: int
    paid_count: int
    upcoming_due: list[FinancialResponse]
