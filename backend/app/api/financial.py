from math import ceil
from uuid import UUID
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import get_db
from app.core.security import get_current_user
from app.core.deps import get_financial_repository
from app.models.user import User
from app.models.financial import Financial
from app.repositories.financial_repository import FinancialRepository
from app.schemas.financial import (
    FinancialCreate,
    FinancialUpdate,
    FinancialResponse,
    FinancialDashboard,
)

router = APIRouter(prefix="/financial", tags=["Financeiro"])


@router.get("", response_model=list[FinancialResponse])
async def list_financials(
    page: int = Query(1, ge=1),
    per_page: int = Query(10, ge=1, le=100),
    status_filter: str = Query(None, alias="status"),
    student_id: UUID = Query(None),
    current_user: User = Depends(get_current_user),
    financial_repo: FinancialRepository = Depends(get_financial_repository),
):
    financials, total = await financial_repo.get_by_school(
        school_id=current_user.school_id,
        page=page,
        per_page=per_page,
        status=status_filter,
        student_id=student_id,
    )
    return financials


@router.get("/dashboard", response_model=FinancialDashboard)
async def get_financial_dashboard(
    current_user: User = Depends(get_current_user),
    financial_repo: FinancialRepository = Depends(get_financial_repository),
):
    now = datetime.now()

    monthly_revenue = await financial_repo.get_monthly_revenue(
        current_user.school_id, now.year, now.month
    )
    overdue_count = await financial_repo.get_overdue_count(current_user.school_id)
    pending_count = await financial_repo.get_pending_count(current_user.school_id)
    paid_count = await financial_repo.get_paid_count(current_user.school_id)
    upcoming_due = await financial_repo.get_upcoming_due(current_user.school_id)

    return FinancialDashboard(
        monthly_revenue=monthly_revenue,
        overdue_count=overdue_count,
        pending_count=pending_count,
        paid_count=paid_count,
        upcoming_due=[FinancialResponse.model_validate(f) for f in upcoming_due],
    )


@router.get("/{financial_id}", response_model=FinancialResponse)
async def get_financial(
    financial_id: UUID,
    current_user: User = Depends(get_current_user),
    financial_repo: FinancialRepository = Depends(get_financial_repository),
):
    financial = await financial_repo.get_by_id(financial_id)

    if not financial or financial.school_id != current_user.school_id:
        raise HTTPException(status_code=404, detail="Registro financeiro não encontrado")

    return financial


@router.post("", response_model=FinancialResponse, status_code=status.HTTP_201_CREATED)
async def create_financial(
    data: FinancialCreate,
    current_user: User = Depends(get_current_user),
    financial_repo: FinancialRepository = Depends(get_financial_repository),
):
    financial = Financial(
        school_id=current_user.school_id,
        **data.model_dump(exclude={"school_id"}),
    )
    return await financial_repo.create(financial)


@router.put("/{financial_id}", response_model=FinancialResponse)
async def update_financial(
    financial_id: UUID,
    data: FinancialUpdate,
    current_user: User = Depends(get_current_user),
    financial_repo: FinancialRepository = Depends(get_financial_repository),
):
    financial = await financial_repo.get_by_id(financial_id)

    if not financial or financial.school_id != current_user.school_id:
        raise HTTPException(status_code=404, detail="Registro financeiro não encontrado")

    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(financial, field, value)

    return await financial_repo.update(financial)


@router.delete("/{financial_id}")
async def delete_financial(
    financial_id: UUID,
    current_user: User = Depends(get_current_user),
    financial_repo: FinancialRepository = Depends(get_financial_repository),
):
    financial = await financial_repo.get_by_id(financial_id)

    if not financial or financial.school_id != current_user.school_id:
        raise HTTPException(status_code=404, detail="Registro financeiro não encontrado")

    await financial_repo.delete(financial)
    return {"message": "Registro financeiro removido com sucesso"}
