from sqlalchemy.orm import Session

from app.exceptions.custom_exception import *
from app.models.user import User

from app.schemas.auth import RegisterSchema

from app.utils.password import hash_password
from app.utils.password import verify_password

from app.utils.jwt_handler import create_access_token


class AuthService:

    @staticmethod
    def register(db: Session, user: RegisterSchema):

        existing = db.query(User).filter(
            User.email == user.email
        ).first()

        if existing:
            raise UserAlreadyExistsException()

        db_user = User(
            username=user.username,
            email=user.email,
            password=hash_password(user.password),
            role=user.role.value
        )

        db.add(db_user)
        db.commit()
        db.refresh(db_user)

        return db_user

    @staticmethod
    def login(db: Session, email: str, password: str):

        user = db.query(User).filter(
            User.email == email
        ).first()

        if not user:
            raise InvalidCredentialsException()

        if not verify_password(password, user.password):
            raise InvalidCredentialsException()

        token = create_access_token(
            {
                "id": user.id,
                "email": user.email,
                "role": user.role
            }
        )

        return {
            "access_token": token,
            "token_type": "bearer"
        }