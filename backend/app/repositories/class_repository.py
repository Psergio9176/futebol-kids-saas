from typing import Optional
from uuid import UUID

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.class_model import Class


class ClassRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, class_id: UUID) -> Optional[Class]:
        result = await self.db.execute(select(Class).where(Class.id == class_id))
        return result.scalar_one_or_none()

    async def get_by_school(
        self,
        school_id: UUID,
        page: int = 1,
        per_page: int = 10,
        search: Optional[str] = None,
    ) -> tuple[list[Class], int]:
        query = select(Class).where(Class.school_id == school_id)

        if search:
            query = query.where(Class.name.ilike(f"%{search}%"))

        count_query = select(func.count()).select_from(query.subquery())
        total = (await self.db.execute(count_query)).scalar()

        result = await self.db.execute(
            query.order_by(Class.name.asc()).offset((page - 1) * per_page).limit(per_page)
        )
        classes = result.scalars().all()
        return classes, total

    async def create(self, class_obj: Class) -> Class:
        self.db.add(class_obj)
        await self.db.flush()
        return class_obj

    async def update(self, class_obj: Class) -> Class:
        await self.db.flush()
        return class_obj

    async def delete(self, class_obj: Class) -> None:
        await self.db.delete(class_obj)
        await self.db.flush()

    async def count_by_school(self, school_id: UUID) -> int:
        result = await self.db.execute(
            select(func.count()).where(Class.school_id == school_id)
        )
        return result.scalar()
