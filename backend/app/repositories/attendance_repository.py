from typing import Optional
from uuid import UUID
from datetime import date

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.attendance import Attendance


class AttendanceRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, attendance_id: UUID) -> Optional[Attendance]:
        result = await self.db.execute(select(Attendance).where(Attendance.id == attendance_id))
        return result.scalar_one_or_none()

    async def get_by_class_and_date(
        self, class_id: UUID, attendance_date: date, school_id: UUID
    ) -> list[Attendance]:
        result = await self.db.execute(
            select(Attendance).where(
                Attendance.class_id == class_id,
                Attendance.date == attendance_date,
                Attendance.school_id == school_id,
            )
        )
        return result.scalars().all()

    async def get_by_student(
        self, student_id: UUID, page: int = 1, per_page: int = 10
    ) -> tuple[list[Attendance], int]:
        query = select(Attendance).where(Attendance.student_id == student_id)
        count_query = select(func.count()).select_from(query.subquery())
        total = (await self.db.execute(count_query)).scalar()

        result = await self.db.execute(
            query.order_by(Attendance.date.desc()).offset((page - 1) * per_page).limit(per_page)
        )
        attendances = result.scalars().all()
        return attendances, total

    async def create(self, attendance: Attendance) -> Attendance:
        self.db.add(attendance)
        await self.db.flush()
        return attendance

    async def update(self, attendance: Attendance) -> Attendance:
        await self.db.flush()
        return attendance

    async def get_frequency_by_student(
        self, student_id: UUID, start_date: date, end_date: date
    ) -> dict:
        total = await self.db.execute(
            select(func.count()).where(
                Attendance.student_id == student_id,
                Attendance.date.between(start_date, end_date),
            )
        )
        present = await self.db.execute(
            select(func.count()).where(
                Attendance.student_id == student_id,
                Attendance.date.between(start_date, end_date),
                Attendance.status == "present",
            )
        )
        return {
            "total": total.scalar(),
            "present": present.scalar(),
        }
