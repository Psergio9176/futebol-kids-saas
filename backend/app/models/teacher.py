import uuid
from datetime import datetime, timezone

from sqlalchemy import Column, String, Boolean, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship

from app.database.session import Base
from app.database.types import UUIDType


class Teacher(Base):
    __tablename__ = "teachers"

    id = Column(UUIDType(), primary_key=True, default=uuid.uuid4)
    school_id = Column(UUIDType(), ForeignKey("schools.id"), nullable=False, index=True)

    full_name = Column(String(255), nullable=False)
    cpf = Column(String(14), unique=True, nullable=True)
    email = Column(String(255), nullable=True)
    phone = Column(String(20), nullable=True)
    specialty = Column(String(255), nullable=True)
    categories = Column(String(500), nullable=True)

    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))

    school = relationship("School", backref="teachers")
