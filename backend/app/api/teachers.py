from math import ceil
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import get_db
from app.core.security import get_current_user
from app.core.deps import get_teacher_repository
from app.models.user import User
from app.models.teacher import Teacher
from app.repositories.teacher_repository import TeacherRepository
from app.schemas.teacher import (
    TeacherCreate,
    TeacherUpdate,
    TeacherResponse,
    PaginatedTeacherResponse,
)

router = APIRouter(prefix="/teachers", tags=["Professores"])


@router.get("", response_model=PaginatedTeacherResponse)
async def list_teachers(
    page: int = Query(1, ge=1),
    per_page: int = Query(10, ge=1, le=100),
    search: str = Query(None),
    current_user: User = Depends(get_current_user),
    teacher_repo: TeacherRepository = Depends(get_teacher_repository),
):
    teachers, total = await teacher_repo.get_by_school(
        school_id=current_user.school_id,
        page=page,
        per_page=per_page,
        search=search,
    )

    return PaginatedTeacherResponse(
        items=[TeacherResponse.model_validate(t) for t in teachers],
        total=total,
        page=page,
        per_page=per_page,
        total_pages=ceil(total / per_page) if total > 0 else 0,
    )


@router.get("/{teacher_id}", response_model=TeacherResponse)
async def get_teacher(
    teacher_id: UUID,
    current_user: User = Depends(get_current_user),
    teacher_repo: TeacherRepository = Depends(get_teacher_repository),
):
    teacher = await teacher_repo.get_by_id(teacher_id)

    if not teacher or teacher.school_id != current_user.school_id:
        raise HTTPException(status_code=404, detail="Professor não encontrado")

    return teacher


@router.post("", response_model=TeacherResponse, status_code=status.HTTP_201_CREATED)
async def create_teacher(
    data: TeacherCreate,
    current_user: User = Depends(get_current_user),
    teacher_repo: TeacherRepository = Depends(get_teacher_repository),
):
    teacher = Teacher(
        school_id=current_user.school_id,
        **data.model_dump(exclude={"school_id"}),
    )
    return await teacher_repo.create(teacher)


@router.put("/{teacher_id}", response_model=TeacherResponse)
async def update_teacher(
    teacher_id: UUID,
    data: TeacherUpdate,
    current_user: User = Depends(get_current_user),
    teacher_repo: TeacherRepository = Depends(get_teacher_repository),
):
    teacher = await teacher_repo.get_by_id(teacher_id)

    if not teacher or teacher.school_id != current_user.school_id:
        raise HTTPException(status_code=404, detail="Professor não encontrado")

    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(teacher, field, value)

    return await teacher_repo.update(teacher)


@router.delete("/{teacher_id}")
async def delete_teacher(
    teacher_id: UUID,
    current_user: User = Depends(get_current_user),
    teacher_repo: TeacherRepository = Depends(get_teacher_repository),
):
    teacher = await teacher_repo.get_by_id(teacher_id)

    if not teacher or teacher.school_id != current_user.school_id:
        raise HTTPException(status_code=404, detail="Professor não encontrado")

    await teacher_repo.delete(teacher)
    return {"message": "Professor removido com sucesso"}
