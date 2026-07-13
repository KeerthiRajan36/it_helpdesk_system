from datetime import datetime
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field


class AssetStatus(str, Enum):
    AVAILABLE = "Available"
    ASSIGNED = "Assigned"
    MAINTENANCE = "Maintenance"
    RETIRED = "Retired"


class AssetBase(BaseModel):
    asset_name: str = Field(..., max_length=150)
    asset_tag: str = Field(..., max_length=100)
    asset_type: str = Field(..., max_length=100)
    serial_number: str = Field(..., max_length=150)
    status: AssetStatus = AssetStatus.AVAILABLE


class AssetCreate(AssetBase):
    pass


class AssetUpdate(BaseModel):
    asset_name: str | None = None
    asset_tag: str | None = None
    asset_type: str | None = None
    serial_number: str | None = None
    status: AssetStatus | None = None


class AssetResponse(AssetBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)