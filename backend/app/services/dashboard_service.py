from uuid import UUID
from datetime import date, datetime
from decimal import Decimal

from app.repositories.student_repository import StudentRepository
from app.repositories.teacher_repository import TeacherRepository
from app.repositories.class_repository import ClassRepository
from app.repositories.financial_repository import FinancialRepository
from app.repositories.attendance_repository import AttendanceRepository


class DashboardService:
    def __init__(
        self,
        student_repo: StudentRepository,
        teacher_repo: TeacherRepository,
        class_repo: ClassRepository,
        financial_repo: FinancialRepository,
        attendance_repo: AttendanceRepository,
    ):
        self.student_repo = student_repo
        self.teacher_repo = teacher_repo
        self.class_repo = class_repo
        self.financial_repo = financial_repo
        self.attendance_repo = attendance_repo

    async def get_dashboard_data(self, school_id: UUID) -> dict:
        now = datetime.now()

        total_students = await self.student_repo.count_by_school(school_id)
        active_students = await self.student_repo.count_active_by_school(school_id)
        total_teachers = await self.class_repo.count_by_school(school_id)
        total_classes = await self.class_repo.count_by_school(school_id)

        monthly_revenue = await self.financial_repo.get_monthly_revenue(
            school_id, now.year, now.month
        )
        overdue_count = await self.financial_repo.get_overdue_count(school_id)
        upcoming_due = await self.financial_repo.get_upcoming_due(school_id)

        return {
            "total_students": total_students,
            "active_students": active_students,
            "new_enrollments": 0,
            "monthly_revenue": float(monthly_revenue),
            "overdue_payments": overdue_count,
            "upcoming_due": [
                {
                    "id": str(f.id),
                    "amount": float(f.amount),
                    "due_date": f.due_date.isoformat(),
                    "student_id": str(f.student_id),
                }
                for f in upcoming_due
            ],
            "total_classes": total_classes,
            "total_teachers": total_teachers,
            "birthday_students": [],
        }
