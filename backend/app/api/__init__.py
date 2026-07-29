from fastapi import APIRouter

from app.api import (
    auth,
    students,
    teachers,
    categories,
    classes,
    attendance,
    financial,
    dashboard,
    documents,
)

api_router = APIRouter()

api_router.include_router(auth.router)
api_router.include_router(dashboard.router)
api_router.include_router(students.router)
api_router.include_router(teachers.router)
api_router.include_router(categories.router)
api_router.include_router(classes.router)
api_router.include_router(attendance.router)
api_router.include_router(financial.router)
api_router.include_router(documents.router)
