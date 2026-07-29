import uuid
from datetime import datetime, timezone

from sqlalchemy import Column, String, Boolean, DateTime, ForeignKey, Numeric, Date, Text
from sqlalchemy.orm import relationship

from app.database.session import Base
from app.database.types import UUIDType


class Financial(Base):
    __tablename__ = "financials"

    id = Column(UUIDType(), primary_key=True, default=uuid.uuid4)
    school_id = Column(UUIDType(), ForeignKey("schools.id"), nullable=False, index=True)
    student_id = Column(UUIDType(), ForeignKey("students.id"), nullable=False, index=True)

    amount = Column(Numeric(10, 2), nullable=False)
    due_date = Column(Date, nullable=False)
    payment_date = Column(Date, nullable=True)
    status = Column(String(20), default="pending", nullable=False)
    observations = Column(String(1000), nullable=True)

    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))
    updated_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc))

    school = relationship("School", backref="financials")
    student = relationship("Student", backref="financials")
