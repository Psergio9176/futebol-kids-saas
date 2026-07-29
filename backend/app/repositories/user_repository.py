from typing import Optional
from uuid import UUID

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User


class UserRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, user_id: UUID) -> Optional[User]:
        result = await self.db.execute(select(User).where(User.id == user_id))
        return result.scalar_one_or_none()

    async def get_by_email(self, email: str) -> Optional[User]:
        result = await self.db.execute(select(User).where(User.email == email))
        return result.scalar_one_or_none()

    async def get_by_school(
        self, school_id: UUID, page: int = 1, per_page: int = 10
    ) -> tuple[list[User], int]:
        query = select(User).where(User.school_id == school_id)
        count_query = select(func.count()).select_from(query.subquery())

        total = (await self.db.execute(count_query)).scalar()
        result = await self.db.execute(
            query.offset((page - 1) * per_page).limit(per_page)
        )
        users = result.scalars().all()
        return users, total

    async def create(self, user: User) -> User:
        self.db.add(user)
        await self.db.flush()
        return user

    async def update(self, user: User) -> User:
        await self.db.flush()
        return user

    async def delete(self, user: User) -> None:
        await self.db.delete(user)
        await self.db.flush()
