from datetime import datetime

from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import DateTime

from sqlalchemy.orm import relationship

from app.database import Base


class Asset(Base):
    __tablename__ = "assets"

    id = Column(Integer, primary_key=True, index=True)

    asset_name = Column(String(150), nullable=False)

    asset_tag = Column(
        String(100),
        unique=True,
        nullable=False,
        index=True
    )

    asset_type = Column(String(100), nullable=False)

    serial_number = Column(
        String(150),
        unique=True,
        nullable=False
    )

    status = Column(
        String(50),
        default="Available"
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    requests = relationship(
        "ServiceRequest",
        back_populates="asset",
        cascade="all, delete"
    )