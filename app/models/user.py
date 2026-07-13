from datetime import datetime

from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship

from app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    username = Column(String(100), nullable=False)

    email = Column(String(120), unique=True, nullable=False, index=True)

    password = Column(String(255), nullable=False)

    role = Column(String(30), nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)

    # Employee Requests
    employee_requests = relationship(
        "ServiceRequest",
        foreign_keys="ServiceRequest.employee_id",
        back_populates="employee",
        cascade="all, delete"
    )

    # Assigned Support Requests
    assigned_requests = relationship(
        "ServiceRequest",
        foreign_keys="ServiceRequest.support_id",
        back_populates="support"
    )