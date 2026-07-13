from datetime import datetime
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field


class PriorityEnum(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"
    CRITICAL = "Critical"


class RequestStatus(str, Enum):
    OPEN = "Open"
    ASSIGNED = "Assigned"
    IN_PROGRESS = "In Progress"
    RESOLVED = "Resolved"
    CLOSED = "Closed"


class RequestCreate(BaseModel):
    asset_id: int

    issue_title: str = Field(..., max_length=255)

    description: str

    priority: PriorityEnum = PriorityEnum.MEDIUM


class RequestUpdate(BaseModel):
    issue_title: str | None = None

    description: str | None = None

    priority: PriorityEnum | None = None

    status: RequestStatus | None = None


class AssignSupportSchema(BaseModel):
    support_id: int


class RequestResponse(BaseModel):
    id: int

    employee_id: int

    asset_id: int

    support_id: int | None

    issue_title: str

    description: str

    priority: PriorityEnum

    status: RequestStatus

    created_at: datetime

    resolution_date: datetime | None

    model_config = ConfigDict(from_attributes=True)