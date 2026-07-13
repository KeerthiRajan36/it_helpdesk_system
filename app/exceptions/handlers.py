from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.exceptions.custom_exception import (
    AssetTagExistsException,
    SerialNumberExistsException,
    UserAlreadyExistsException,
    InvalidCredentialsException,
    AssetNotFoundException,
    RequestNotFoundException,
    UserNotFoundException,
    UnauthorizedException,
    ForbiddenException,
    ClosedRequestException,
    InvalidSupportException,
)


def register_exception_handlers(app: FastAPI):

    @app.exception_handler(UserAlreadyExistsException)
    async def user_exists_handler(
        request: Request,
        exc: UserAlreadyExistsException
    ):
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "message": "User already exists"
            }
        )

    @app.exception_handler(InvalidCredentialsException)
    async def invalid_credentials_handler(
        request: Request,
        exc: InvalidCredentialsException
    ):
        return JSONResponse(
            status_code=401,
            content={
                "success": False,
                "message": "Invalid email or password"
            }
        )

    @app.exception_handler(AssetTagExistsException)
    async def asset_tag_handler(
        request: Request,
        exc: AssetTagExistsException
    ):
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "message": "Asset tag already exists"
            }
        )

    @app.exception_handler(SerialNumberExistsException)
    async def serial_handler(
        request: Request,
        exc: SerialNumberExistsException
    ):
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "message": "Serial number already exists"
            }
        )

    @app.exception_handler(AssetNotFoundException)
    async def asset_not_found_handler(
        request: Request,
        exc: AssetNotFoundException
    ):
        return JSONResponse(
            status_code=404,
            content={
                "success": False,
                "message": "Asset not found"
            }
        )

    @app.exception_handler(RequestNotFoundException)
    async def request_not_found_handler(
        request: Request,
        exc: RequestNotFoundException
    ):
        return JSONResponse(
            status_code=404,
            content={
                "success": False,
                "message": "Service request not found"
            }
        )

    @app.exception_handler(UserNotFoundException)
    async def user_not_found_handler(
        request: Request,
        exc: UserNotFoundException
    ):
        return JSONResponse(
            status_code=404,
            content={
                "success": False,
                "message": "User not found"
            }
        )

    @app.exception_handler(UnauthorizedException)
    async def unauthorized_handler(
        request: Request,
        exc: UnauthorizedException
    ):
        return JSONResponse(
            status_code=401,
            content={
                "success": False,
                "message": "Unauthorized"
            }
        )

    @app.exception_handler(ForbiddenException)
    async def forbidden_handler(
        request: Request,
        exc: ForbiddenException
    ):
        return JSONResponse(
            status_code=403,
            content={
                "success": False,
                "message": "Forbidden"
            }
        )

    @app.exception_handler(ClosedRequestException)
    async def closed_request_handler(
        request: Request,
        exc: ClosedRequestException
    ):
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "message": "Closed requests cannot be modified"
            }
        )

    @app.exception_handler(InvalidSupportException)
    async def invalid_support_handler(
        request: Request,
        exc: InvalidSupportException
    ):
        return JSONResponse(
            status_code=400,
            content={
                "success": False,
                "message": "Selected user is not an IT Support user"
            }
        )