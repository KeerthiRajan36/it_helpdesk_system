from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user

from app.schemas.service_request import (
    RequestCreate,
    RequestUpdate
)

from app.services.request_service import RequestService

from app.utils.roles import (
    employee_required,
    admin_or_support
)

router = APIRouter(
    prefix="/requests",
    tags=["Service Requests"]
)


@router.post("")
def create_request(
    request: RequestCreate,
    db: Session = Depends(get_db),
    current_user=Depends(employee_required)
):
    return RequestService.create_request(
        db,
        current_user.id,
        request
    )


@router.get("")
def get_requests(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return RequestService.get_requests(db)


@router.get("/{request_id}")
def get_request(
    request_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return RequestService.get_request(
        db,
        request_id
    )


@router.put("/{request_id}")
def update_request(
    request_id: int,
    request: RequestUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(admin_or_support)
):
    return RequestService.update_request(
        db,
        request_id,
        current_user,
        request
    )


@router.post("/{request_id}/assign/{support_id}")
def assign_request(
    request_id: int,
    support_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(admin_or_support)
):
    return RequestService.assign_support(
        db,
        request_id,
        support_id
    )


@router.get("/support/{support_id}")
def support_requests(
    support_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return RequestService.get_support_requests(
        db,
        support_id
    )