from datetime import datetime

from sqlalchemy.orm import Session

from app.exceptions.custom_exception import AssetNotFoundException, RequestNotFoundException, UserNotFoundException
from app.models.asset import Asset
from app.models.service_request import ServiceRequest
from app.models.user import User

from app.schemas.service_request import RequestCreate
from app.schemas.service_request import RequestUpdate


class RequestService:

    @staticmethod
    def create_request(
        db: Session,
        employee_id: int,
        request: RequestCreate
    ):

        asset = db.query(Asset).filter(
            Asset.id == request.asset_id
        ).first()

        if not asset:
            raise AssetNotFoundException()

        db_request = ServiceRequest(
            employee_id=employee_id,
            asset_id=request.asset_id,
            issue_title=request.issue_title,
            description=request.description,
            priority=request.priority.value,
            status="Open"
        )

        db.add(db_request)

        db.commit()

        db.refresh(db_request)

        return db_request
    
class RequestService(RequestService):

    @staticmethod
    def get_requests(db: Session):

        return db.query(ServiceRequest).all()

    @staticmethod
    def get_request(db: Session, request_id: int):

        request = db.query(ServiceRequest).filter(
            ServiceRequest.id == request_id
        ).first()

        if not request:
            raise RequestNotFoundException()

        return request
    
class RequestService(RequestService):

    @staticmethod
    def update_request(
        db: Session,
        request_id: int,
        current_user,
        request: RequestUpdate
    ):

        db_request = db.query(ServiceRequest).filter(
            ServiceRequest.id == request_id
        ).first()

        if not db_request:
            raise RequestNotFoundException()

        if db_request.status == "Closed":
            raise Exception(
                "Closed Requests Cannot Be Updated"
            )

        if (
            current_user.role == "IT Support"
            and db_request.support_id != current_user.id
        ):
            raise Exception(
                "You are not assigned to this request"
            )

        data = request.model_dump(exclude_unset=True)

        for key, value in data.items():

            if hasattr(value, "value"):
                value = value.value

            setattr(db_request, key, value)

        if db_request.status == "Resolved":

            db_request.resolution_date = datetime.utcnow()

        db.commit()

        db.refresh(db_request)

        return db_request
    
class RequestService(RequestService):

    @staticmethod
    def assign_support(
        db: Session,
        request_id: int,
        support_id: int
    ):

        request = db.query(ServiceRequest).filter(
            ServiceRequest.id == request_id
        ).first()

        if not request:
            raise RequestNotFoundException()

        support = db.query(User).filter(
            User.id == support_id
        ).first()

        if not support:
            raise UserNotFoundException()

        if support.role != "IT Support":
            raise Exception(
                "Selected User Is Not IT Support"
            )

        request.support_id = support_id

        request.status = "Assigned"

        db.commit()

        db.refresh(request)

        return request

    @staticmethod
    def get_support_requests(
        db: Session,
        support_id: int
    ):

        return db.query(ServiceRequest).filter(
            ServiceRequest.support_id == support_id
        ).all()