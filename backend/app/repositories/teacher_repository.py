from typing import Optional
from uuid import UUID

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.teacher import Teacher


class TeacherRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, teacher_id: UUID) -> Optional[Teacher]:
        result = await self.db.execute(select(Teacher).where(Teacher.id == teacher_id))
        return result.scalar_one_or_none()

    async def get_by_school(
        self,
        school_id: UUID,
        page: int = 1,
        per_page: int = 10,
        search: Optional[str] = None,
    ) -> tuple[list[Teacher], int]:
        query = select(Teacher).where(Teacher.school_id == school_id)

        if search:
            query = query.where(Teacher.full_name.ilike(f"%{search}%"))

        count_query = select(func.count()).select_from(query.subquery())
        total = (await self.db.execute(count_query)).scalar()

        result = await self.db.execute(
            query.order_by(Teacher.full_name.asc()).offset((page - 1) * per_page).limit(per_page)
        )
        teachers = result.scalars().all()
        return teachers, total

    async def create(self, teacher: Teacher) -> Teacher:
        self.db.add(teacher)
        await self.db.flush()
        return teacher

    async def update(self, teacher: Teacher) -> Teacher:
        await self.db.flush()
        return teacher

    async def delete(self, teacher: Teacher) -> None:
        await self.db.delete(teacher)
        await self.db.flush()

    async def count_by_school(self, school_id: UUID) -> int:
        result = await self.db.execute(
            select(func.count()).where(Teacher.school_id == school_id)
        )
        return result.scalar()
