from app.schemas.school import SchoolCreate, SchoolUpdate, SchoolResponse
from app.schemas.user import (
    UserCreate, UserUpdate, UserResponse,
    LoginRequest, TokenResponse, RefreshTokenRequest,
    ChangePasswordRequest, ForgotPasswordRequest, ResetPasswordRequest,
)
from app.schemas.student import StudentCreate, StudentUpdate, StudentResponse, PaginatedStudentResponse
from app.schemas.teacher import TeacherCreate, TeacherUpdate, TeacherResponse, PaginatedTeacherResponse
from app.schemas.category import CategoryCreate, CategoryUpdate, CategoryResponse
from app.schemas.class_schema import ClassCreate, ClassUpdate, ClassResponse
from app.schemas.attendance import AttendanceCreate, AttendanceUpdate, AttendanceResponse
from app.schemas.financial import FinancialCreate, FinancialUpdate, FinancialResponse, FinancialDashboard
from app.schemas.document import DocumentCreate, DocumentResponse
from app.schemas.common import PaginatedResponse, MessageResponse, ErrorResponse
