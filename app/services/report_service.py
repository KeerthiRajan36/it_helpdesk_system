from sqlalchemy.orm import Session

from app.models.service_request import ServiceRequest


class ReportService:

    @staticmethod
    def employee_requests(
        db: Session,
        employee_id: int
    ):

        return db.query(ServiceRequest).filter(
            ServiceRequest.employee_id == employee_id
        ).all()

    @staticmethod
    def asset_requests(
        db: Session,
        asset_id: int
    ):

        return db.query(ServiceRequest).filter(
            ServiceRequest.asset_id == asset_id
        ).all()

    @staticmethod
    def filter_requests(
        db: Session,
        priority,
        status,
        page,
        limit
    ):

        query = db.query(ServiceRequest)

        if priority:
            query = query.filter(
                ServiceRequest.priority == priority
            )

        if status:
            query = query.filter(
                ServiceRequest.status == status
            )

        return query.offset(
            (page - 1) * limit
        ).limit(limit).all()