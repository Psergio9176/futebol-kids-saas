from datetime import date
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.session import get_db
from app.core.security import get_current_user
from app.core.deps import get_attendance_repository
from app.models.user import User
from app.models.attendance import Attendance
from app.repositories.attendance_repository import AttendanceRepository
from app.schemas.attendance import (
    AttendanceCreate,
    AttendanceUpdate,
    AttendanceResponse,
)

router = APIRouter(prefix="/attendance", tags=["Presença"])


@router.get("", response_model=list[AttendanceResponse])
async def list_attendance(
    class_id: UUID = Query(None),
    student_id: UUID = Query(None),
    attendance_date: date = Query(None),
    current_user: User = Depends(get_current_user),
    attendance_repo: AttendanceRepository = Depends(get_attendance_repository),
):
    if class_id and attendance_date:
        attendances = await attendance_repo.get_by_class_and_date(
            class_id, attendance_date, current_user.school_id
        )
        return attendances

    if student_id:
        attendances, _ = await attendance_repo.get_by_student(student_id)
        return attendances

    return []


@router.post("", response_model=AttendanceResponse, status_code=status.HTTP_201_CREATED)
async def create_attendance(
    data: AttendanceCreate,
    current_user: User = Depends(get_current_user),
    attendance_repo: AttendanceRepository = Depends(get_attendance_repository),
):
    attendance = Attendance(
        school_id=current_user.school_id,
        **data.model_dump(exclude={"school_id"}),
    )
    return await attendance_repo.create(attendance)


@router.put("/{attendance_id}", response_model=AttendanceResponse)
async def update_attendance(
    attendance_id: UUID,
    data: AttendanceUpdate,
    current_user: User = Depends(get_current_user),
    attendance_repo: AttendanceRepository = Depends(get_attendance_repository),
):
    attendance = await attendance_repo.get_by_id(attendance_id)

    if not attendance or attendance.school_id != current_user.school_id:
        raise HTTPException(status_code=404, detail="Registro de presença não encontrado")

    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(attendance, field, value)

    return await attendance_repo.update(attendance)


@router.get("/frequency/{student_id}")
async def get_student_frequency(
    student_id: UUID,
    start_date: date = Query(...),
    end_date: date = Query(...),
    current_user: User = Depends(get_current_user),
    attendance_repo: AttendanceRepository = Depends(get_attendance_repository),
):
    frequency = await attendance_repo.get_frequency_by_student(
        student_id, start_date, end_date
    )
    return frequency
