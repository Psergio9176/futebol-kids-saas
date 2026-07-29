import uuid
from datetime import datetime, timezone

from sqlalchemy import Column, String, Boolean, DateTime, ForeignKey, Date, Text
from sqlalchemy.orm import relationship

from app.database.session import Base
from app.database.types import UUIDType


class Student(Base):
    __tablename__ = "students"

    id = Column(UUIDType(), primary_key=True, default=uuid.uuid4)
    school_id = Column(UUIDType(), ForeignKey("schools.id"), nullable=False, index=True)
    category_id = Column(UUIDType(), ForeignKey("categories.id"), nullable=True, index=True)
    teacher_id = Column(UUIDType(), ForeignKey("teachers.id"), nullable=True, index=True)
    class_id = Column(UUIDType(), ForeignKey("classes.id"), nullable=True, index=True)

    full_name = Column(String(255), nullable=False)
    photo_url = Column(String(500), nullable=True)
    birth_date = Column(Date, nullable=True)
    gender = Column(String(1), nullable=True)
    cpf = Column(String(14), nullable=True)
    rg = Column(String(20), nullable=True)
    guardian_name = Column(String(255), nullable=True)
    guardian_cpf = Column(String(14), nullable=True)
    phone = Column(String(20), nullable=True)
    whatsapp = Column(String(20), nullable=True)
    email = Column(String(255), nullable=True)
    address = Column(String(500), nullable=True)
    enrollment_date = Column(Date, nullable=True)
    status = Column(String(20), default="active", nullable=False)
    observations = Column(String(1000), nullable=True)
    medical_certificate_url = Column(String(500), nullable=True)

    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))

    school = relationship("School", backref="students")
    category = relationship("Category", backref="students")
    teacher = relationship("Teacher", backref="students")
    turma = relationship("Class", backref="students")
