from math import ceil
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import get_db
from app.core.security import get_current_user
from app.core.deps import get_student_repository
from app.models.user import User
from app.models.student import Student
from app.repositories.student_repository import StudentRepository
from app.schemas.student import (
    StudentCreate,
    StudentUpdate,
    StudentResponse,
    PaginatedStudentResponse,
)

router = APIRouter(prefix="/students", tags=["Alunos"])


@router.get("", response_model=PaginatedStudentResponse)
async def list_students(
    page: int = Query(1, ge=1),
    per_page: int = Query(10, ge=1, le=100),
    search: str = Query(None),
    category_id: UUID = Query(None),
    teacher_id: UUID = Query(None),
    class_id: UUID = Query(None),
    status_filter: str = Query(None, alias="status"),
    sort_by: str = Query("created_at"),
    sort_order: str = Query("desc"),
    current_user: User = Depends(get_current_user),
    student_repo: StudentRepository = Depends(get_student_repository),
):
    students, total = await student_repo.get_by_school(
        school_id=current_user.school_id,
        page=page,
        per_page=per_page,
        search=search,
        category_id=category_id,
        teacher_id=teacher_id,
        class_id=class_id,
        status=status_filter,
        sort_by=sort_by,
        sort_order=sort_order,
    )

    return PaginatedStudentResponse(
        items=[StudentResponse.model_validate(s) for s in students],
        total=total,
        page=page,
        per_page=per_page,
        total_pages=ceil(total / per_page) if total > 0 else 0,
    )


@router.get("/{student_id}", response_model=StudentResponse)
async def get_student(
    student_id: UUID,
    current_user: User = Depends(get_current_user),
    student_repo: StudentRepository = Depends(get_student_repository),
):
    student = await student_repo.get_by_id(student_id)

    if not student or student.school_id != current_user.school_id:
        raise HTTPException(status_code=404, detail="Aluno não encontrado")

    return student


@router.post("", response_model=StudentResponse, status_code=status.HTTP_201_CREATED)
async def create_student(
    data: StudentCreate,
    current_user: User = Depends(get_current_user),
    student_repo: StudentRepository = Depends(get_student_repository),
):
    student = Student(
        school_id=current_user.school_id,
        **data.model_dump(exclude={"school_id"}),
    )
    return await student_repo.create(student)


@router.put("/{student_id}", response_model=StudentResponse)
async def update_student(
    student_id: UUID,
    data: StudentUpdate,
    current_user: User = Depends(get_current_user),
    student_repo: StudentRepository = Depends(get_student_repository),
):
    student = await student_repo.get_by_id(student_id)

    if not student or student.school_id != current_user.school_id:
        raise HTTPException(status_code=404, detail="Aluno não encontrado")

    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(student, field, value)

    return await student_repo.update(student)


@router.delete("/{student_id}")
async def delete_student(
    student_id: UUID,
    current_user: User = Depends(get_current_user),
    student_repo: StudentRepository = Depends(get_student_repository),
):
    student = await student_repo.get_by_id(student_id)

    if not student or student.school_id != current_user.school_id:
        raise HTTPException(status_code=404, detail="Aluno não encontrado")

    await student_repo.delete(student)
    return {"message": "Aluno removido com sucesso"}
