from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import get_db
from app.core.security import get_current_user
from app.core.deps import get_category_repository
from app.models.user import User
from app.models.category import Category
from app.repositories.category_repository import CategoryRepository
from app.schemas.category import (
    CategoryCreate,
    CategoryUpdate,
    CategoryResponse,
)

router = APIRouter(prefix="/categories", tags=["Categorias"])


@router.get("", response_model=list[CategoryResponse])
async def list_categories(
    current_user: User = Depends(get_current_user),
    category_repo: CategoryRepository = Depends(get_category_repository),
):
    categories = await category_repo.get_by_school(current_user.school_id)
    return categories


@router.get("/{category_id}", response_model=CategoryResponse)
async def get_category(
    category_id: UUID,
    current_user: User = Depends(get_current_user),
    category_repo: CategoryRepository = Depends(get_category_repository),
):
    category = await category_repo.get_by_id(category_id)

    if not category or category.school_id != current_user.school_id:
        raise HTTPException(status_code=404, detail="Categoria não encontrada")

    return category


@router.post("", response_model=CategoryResponse, status_code=status.HTTP_201_CREATED)
async def create_category(
    data: CategoryCreate,
    current_user: User = Depends(get_current_user),
    category_repo: CategoryRepository = Depends(get_category_repository),
):
    category = Category(
        school_id=current_user.school_id,
        **data.model_dump(exclude={"school_id"}),
    )
    return await category_repo.create(category)


@router.put("/{category_id}", response_model=CategoryResponse)
async def update_category(
    category_id: UUID,
    data: CategoryUpdate,
    current_user: User = Depends(get_current_user),
    category_repo: CategoryRepository = Depends(get_category_repository),
):
    category = await category_repo.get_by_id(category_id)

    if not category or category.school_id != current_user.school_id:
        raise HTTPException(status_code=404, detail="Categoria não encontrada")

    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(category, field, value)

    return await category_repo.update(category)


@router.delete("/{category_id}")
async def delete_category(
    category_id: UUID,
    current_user: User = Depends(get_current_user),
    category_repo: CategoryRepository = Depends(get_category_repository),
):
    category = await category_repo.get_by_id(category_id)

    if not category or category.school_id != current_user.school_id:
        raise HTTPException(status_code=404, detail="Categoria não encontrada")

    await category_repo.delete(category)
    return {"message": "Categoria removida com sucesso"}
