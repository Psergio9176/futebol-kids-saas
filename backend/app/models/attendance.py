import uuid
from datetime import datetime, timezone

from sqlalchemy import Column, String, Boolean, DateTime, ForeignKey, Date
from sqlalchemy.orm import relationship

from app.database.session import Base
from app.database.types import UUIDType


class Attendance(Base):
    __tablename__ = "attendances"

    id = Column(UUIDType(), primary_key=True, default=uuid.uuid4)
    school_id = Column(UUIDType(), ForeignKey("schools.id"), nullable=False, index=True)
    student_id = Column(UUIDType(), ForeignKey("students.id"), nullable=False, index=True)
    class_id = Column(UUIDType(), ForeignKey("classes.id"), nullable=False, index=True)

    date = Column(Date, nullable=False)
    status = Column(String(20), nullable=False, default="present")
    justification = Column(String(500), nullable=True)

    created_at = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    school = relationship("School", backref="attendances")
    student = relationship("Student", backref="attendances")
    turma = relationship("Class", backref="attendances")
