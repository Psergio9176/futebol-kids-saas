import uuid
from datetime import datetime, timezone

from sqlalchemy import Column, String, Boolean, DateTime, ForeignKey, Integer
from sqlalchemy.orm import relationship

from app.database.session import Base
from app.database.types import UUIDType


class Class(Base):
    __tablename__ = "classes"

    id = Column(UUIDType(), primary_key=True, default=uuid.uuid4)
    school_id = Column(UUIDType(), ForeignKey("schools.id"), nullable=False, index=True)
    category_id = Column(UUIDType(), ForeignKey("categories.id"), nullable=True, index=True)
    teacher_id = Column(UUIDType(), ForeignKey("teachers.id"), nullable=True, index=True)

    name = Column(String(255), nullable=False)
    days = Column(String(255), nullable=True)
    schedule = Column(String(100), nullable=True)
    max_students = Column(Integer, default=30)

    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))

    school = relationship("School", backref="classes")
    category = relationship("Category", backref="classes")
    teacher = relationship("Teacher", backref="classes")
