from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import get_db
from app.repositories import (
    UserRepository,
    StudentRepository,
    TeacherRepository,
    CategoryRepository,
    ClassRepository,
    AttendanceRepository,
    FinancialRepository,
    DocumentRepository,
)
from app.services.dashboard_service import DashboardService


def get_user_repository(db: AsyncSession = Depends(get_db)) -> UserRepository:
    return UserRepository(db)


def get_student_repository(db: AsyncSession = Depends(get_db)) -> StudentRepository:
    return StudentRepository(db)


def get_teacher_repository(db: AsyncSession = Depends(get_db)) -> TeacherRepository:
    return TeacherRepository(db)


def get_category_repository(db: AsyncSession = Depends(get_db)) -> CategoryRepository:
    return CategoryRepository(db)


def get_class_repository(db: AsyncSession = Depends(get_db)) -> ClassRepository:
    return ClassRepository(db)


def get_attendance_repository(db: AsyncSession = Depends(get_db)) -> AttendanceRepository:
    return AttendanceRepository(db)


def get_financial_repository(db: AsyncSession = Depends(get_db)) -> FinancialRepository:
    return FinancialRepository(db)


def get_document_repository(db: AsyncSession = Depends(get_db)) -> DocumentRepository:
    return DocumentRepository(db)


def get_dashboard_service(
    student_repo: StudentRepository = Depends(get_student_repository),
    teacher_repo: TeacherRepository = Depends(get_teacher_repository),
    class_repo: ClassRepository = Depends(get_class_repository),
    financial_repo: FinancialRepository = Depends(get_financial_repository),
    attendance_repo: AttendanceRepository = Depends(get_attendance_repository),
) -> DashboardService:
    return DashboardService(student_repo, teacher_repo, class_repo, financial_repo, attendance_repo)
