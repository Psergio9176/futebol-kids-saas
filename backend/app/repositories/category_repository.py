from typing import Optional
from uuid import UUID

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.category import Category


class CategoryRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, category_id: UUID) -> Optional[Category]:
        result = await self.db.execute(select(Category).where(Category.id == category_id))
        return result.scalar_one_or_none()

    async def get_by_school(self, school_id: UUID) -> list[Category]:
        result = await self.db.execute(
            select(Category)
            .where(Category.school_id == school_id, Category.is_active == True)
            .order_by(Category.name.asc())
        )
        return result.scalars().all()

    async def create(self, category: Category) -> Category:
        self.db.add(category)
        await self.db.flush()
        return category

    async def update(self, category: Category) -> Category:
        await self.db.flush()
        return category

    async def delete(self, category: Category) -> None:
        await self.db.delete(category)
        await self.db.flush()
