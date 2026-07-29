from typing import Optional
from uuid import UUID

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.student import Student


class StudentRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, student_id: UUID) -> Optional[Student]:
        result = await self.db.execute(select(Student).where(Student.id == student_id))
        return result.scalar_one_or_none()

    async def get_by_school(
        self,
        school_id: UUID,
        page: int = 1,
        per_page: int = 10,
        search: Optional[str] = None,
        category_id: Optional[UUID] = None,
        teacher_id: Optional[UUID] = None,
        class_id: Optional[UUID] = None,
        status: Optional[str] = None,
        sort_by: str = "created_at",
        sort_order: str = "desc",
    ) -> tuple[list[Student], int]:
        query = select(Student).where(Student.school_id == school_id)

        if search:
            query = query.where(Student.full_name.ilike(f"%{search}%"))
        if category_id:
            query = query.where(Student.category_id == category_id)
        if teacher_id:
            query = query.where(Student.teacher_id == teacher_id)
        if class_id:
            query = query.where(Student.class_id == class_id)
        if status:
            query = query.where(Student.status == status)

        count_query = select(func.count()).select_from(query.subquery())
        total = (await self.db.execute(count_query)).scalar()

        sort_column = getattr(Student, sort_by, Student.created_at)
        if sort_order == "asc":
            query = query.order_by(sort_column.asc())
        else:
            query = query.order_by(sort_column.desc())

        result = await self.db.execute(
            query.offset((page - 1) * per_page).limit(per_page)
        )
        students = result.scalars().all()
        return students, total

    async def create(self, student: Student) -> Student:
        self.db.add(student)
        await self.db.flush()
        return student

    async def update(self, student: Student) -> Student:
        await self.db.flush()
        return student

    async def delete(self, student: Student) -> None:
        await self.db.delete(student)
        await self.db.flush()

    async def count_by_school(self, school_id: UUID) -> int:
        result = await self.db.execute(
            select(func.count()).where(Student.school_id == school_id)
        )
        return result.scalar()

    async def count_active_by_school(self, school_id: UUID) -> int:
        result = await self.db.execute(
            select(func.count()).where(
                Student.school_id == school_id, Student.status == "active"
            )
        )
        return result.scalar()
