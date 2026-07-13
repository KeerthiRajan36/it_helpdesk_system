from datetime import datetime

from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Text
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey

from sqlalchemy.orm import relationship

from app.database import Base


class ServiceRequest(Base):
    __tablename__ = "service_requests"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    employee_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False
    )

    asset_id = Column(
        Integer,
        ForeignKey("assets.id"),
        nullable=False
    )

    support_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=True
    )

    issue_title = Column(
        String(255),
        nullable=False
    )

    description = Column(
        Text,
        nullable=False
    )

    priority = Column(
        String(30),
        default="Medium"
    )

    status = Column(
        String(30),
        default="Open"
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    resolution_date = Column(
        DateTime,
        nullable=True
    )

    employee = relationship(
        "User",
        foreign_keys=[employee_id],
        back_populates="employee_requests"
    )

    support = relationship(
        "User",
        foreign_keys=[support_id],
        back_populates="assigned_requests"
    )

    asset = relationship(
        "Asset",
        back_populates="requests"
    )