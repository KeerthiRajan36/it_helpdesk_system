from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db

from app.utils.roles import admin_required

from app.services.report_service import ReportService

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


@router.get("/employee/{employee_id}")
def employee_report(
    employee_id: int,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return ReportService.employee_requests(
        db,
        employee_id
    )


@router.get("/asset/{asset_id}")
def asset_report(
    asset_id: int,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return ReportService.asset_requests(
        db,
        asset_id
    )


@router.get("/filter")
def filter_requests(
    priority: str = None,
    status: str = None,
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return ReportService.filter_requests(
        db,
        priority,
        status,
        page,
        limit
    )