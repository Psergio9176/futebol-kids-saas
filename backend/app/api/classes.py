from math import ceil
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import get_db
from app.core.security import get_current_user
from app.core.deps import get_class_repository
from app.models.user import User
from app.models.class_model import Class
from app.repositories.class_repository import ClassRepository
from app.schemas.class_schema import (
    ClassCreate,
    ClassUpdate,
    ClassResponse,
)

router = APIRouter(prefix="/classes", tags=["Turmas"])


@router.get("", response_model=list[ClassResponse])
async def list_classes(
    page: int = Query(1, ge=1),
    per_page: int = Query(10, ge=1, le=100),
    search: str = Query(None),
    current_user: User = Depends(get_current_user),
    class_repo: ClassRepository = Depends(get_class_repository),
):
    classes, total = await class_repo.get_by_school(
        school_id=current_user.school_id,
        page=page,
        per_page=per_page,
        search=search,
    )
    return classes


@router.get("/{class_id}", response_model=ClassResponse)
async def get_class(
    class_id: UUID,
    current_user: User = Depends(get_current_user),
    class_repo: ClassRepository = Depends(get_class_repository),
):
    class_obj = await class_repo.get_by_id(class_id)

    if not class_obj or class_obj.school_id != current_user.school_id:
        raise HTTPException(status_code=404, detail="Turma não encontrada")

    return class_obj


@router.post("", response_model=ClassResponse, status_code=status.HTTP_201_CREATED)
async def create_class(
    data: ClassCreate,
    current_user: User = Depends(get_current_user),
    class_repo: ClassRepository = Depends(get_class_repository),
):
    class_obj = Class(
        school_id=current_user.school_id,
        **data.model_dump(exclude={"school_id"}),
    )
    return await class_repo.create(class_obj)


@router.put("/{class_id}", response_model=ClassResponse)
async def update_class(
    class_id: UUID,
    data: ClassUpdate,
    current_user: User = Depends(get_current_user),
    class_repo: ClassRepository = Depends(get_class_repository),
):
    class_obj = await class_repo.get_by_id(class_id)

    if not class_obj or class_obj.school_id != current_user.school_id:
        raise HTTPException(status_code=404, detail="Turma não encontrada")

    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(class_obj, field, value)

    return await class_repo.update(class_obj)


@router.delete("/{class_id}")
async def delete_class(
    class_id: UUID,
    current_user: User = Depends(get_current_user),
    class_repo: ClassRepository = Depends(get_class_repository),
):
    class_obj = await class_repo.get_by_id(class_id)

    if not class_obj or class_obj.school_id != current_user.school_id:
        raise HTTPException(status_code=404, detail="Turma não encontrada")

    await class_repo.delete(class_obj)
    return {"message": "Turma removida com sucesso"}
