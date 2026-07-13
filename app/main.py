from fastapi import FastAPI

from app.database import Base, engine

from app.models import *

from app.exceptions.handlers import register_exception_handlers

from app.routers import (
    auth,
    asset,
    request,
    report
)

app = FastAPI(
    title="IT Helpdesk Asset Service Request System"
)

Base.metadata.create_all(bind=engine)

register_exception_handlers(app)

app.include_router(auth.router)
app.include_router(asset.router)
app.include_router(request.router)
app.include_router(report.router)


@app.get("/")
def home():
    return {
        "message": "IT Helpdesk Asset Service Request System"
    }