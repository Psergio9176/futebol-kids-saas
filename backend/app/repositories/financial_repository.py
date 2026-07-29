from typing import Optional
from uuid import UUID
from decimal import Decimal
from datetime import date

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.financial import Financial


class FinancialRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, financial_id: UUID) -> Optional[Financial]:
        result = await self.db.execute(select(Financial).where(Financial.id == financial_id))
        return result.scalar_one_or_none()

    async def get_by_school(
        self,
        school_id: UUID,
        page: int = 1,
        per_page: int = 10,
        status: Optional[str] = None,
        student_id: Optional[UUID] = None,
    ) -> tuple[list[Financial], int]:
        query = select(Financial).where(Financial.school_id == school_id)

        if status:
            query = query.where(Financial.status == status)
        if student_id:
            query = query.where(Financial.student_id == student_id)

        count_query = select(func.count()).select_from(query.subquery())
        total = (await self.db.execute(count_query)).scalar()

        result = await self.db.execute(
            query.order_by(Financial.due_date.desc()).offset((page - 1) * per_page).limit(per_page)
        )
        financials = result.scalars().all()
        return financials, total

    async def create(self, financial: Financial) -> Financial:
        self.db.add(financial)
        await self.db.flush()
        return financial

    async def update(self, financial: Financial) -> Financial:
        await self.db.flush()
        return financial

    async def delete(self, financial: Financial) -> None:
        await self.db.delete(financial)
        await self.db.flush()

    async def get_monthly_revenue(self, school_id: UUID, year: int, month: int) -> Decimal:
        result = await self.db.execute(
            select(func.coalesce(func.sum(Financial.amount), 0)).where(
                Financial.school_id == school_id,
                Financial.status == "paid",
                func.extract("year", Financial.payment_date) == year,
                func.extract("month", Financial.payment_date) == month,
            )
        )
        return result.scalar()

    async def get_overdue_count(self, school_id: UUID) -> int:
        result = await self.db.execute(
            select(func.count()).where(
                Financial.school_id == school_id,
                Financial.status == "pending",
                Financial.due_date < date.today(),
            )
        )
        return result.scalar()

    async def get_pending_count(self, school_id: UUID) -> int:
        result = await self.db.execute(
            select(func.count()).where(
                Financial.school_id == school_id,
                Financial.status == "pending",
            )
        )
        return result.scalar()

    async def get_paid_count(self, school_id: UUID) -> int:
        result = await self.db.execute(
            select(func.count()).where(
                Financial.school_id == school_id,
                Financial.status == "paid",
            )
        )
        return result.scalar()

    async def get_upcoming_due(self, school_id: UUID, limit: int = 5) -> list[Financial]:
        result = await self.db.execute(
            select(Financial).where(
                Financial.school_id == school_id,
                Financial.status == "pending",
                Financial.due_date >= date.today(),
            )
            .order_by(Financial.due_date.asc())
            .limit(limit)
        )
        return result.scalars().all()
