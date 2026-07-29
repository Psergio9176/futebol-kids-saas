from uuid import UUID
from math import ceil

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import get_db
from app.core.security import get_current_user
from app.core.deps import get_document_repository, get_dashboard_service
from app.models.user import User
from app.repositories.document_repository import DocumentRepository
from app.services.dashboard_service import DashboardService
from app.schemas.document import DocumentCreate, DocumentResponse
from app.schemas.common import MessageResponse

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


@router.get("")
async def get_dashboard(
    current_user: User = Depends(get_current_user),
    dashboard_service: DashboardService = Depends(get_dashboard_service),
):
    return await dashboard_service.get_dashboard_data(current_user.school_id)
