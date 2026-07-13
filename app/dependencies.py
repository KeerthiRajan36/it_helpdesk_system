from fastapi import Depends
from fastapi import HTTPException
from fastapi import status

from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials

from jose import JWTError

from sqlalchemy.orm import Session

from app.database import get_db

from app.models.user import User

from app.utils.jwt_handler import decode_access_token


security = HTTPBearer()


def get_current_user(
    credential: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
):

    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid Authentication"
    )

    token = credential.credentials

    payload = decode_access_token(token)

    if payload is None:
        raise credentials_exception

    user = db.query(User).filter(
        User.id == payload["id"]
    ).first()

    if not user:
        raise credentials_exception

    return user