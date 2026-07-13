from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database import get_db

from app.dependencies import get_current_user

from app.schemas.asset import AssetCreate
from app.schemas.asset import AssetUpdate

from app.services.asset_service import AssetService

from app.utils.roles import admin_required

router = APIRouter(
    prefix="/assets",
    tags=["Assets"]
)


@router.post("")
def create_asset(
    asset: AssetCreate,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return AssetService.create_asset(
        db,
        asset
    )


@router.get("")
def get_assets(
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return AssetService.get_assets(db)


@router.get("/{asset_id}")
def get_asset(
    asset_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user)
):
    return AssetService.get_asset(
        db,
        asset_id
    )


@router.put("/{asset_id}")
def update_asset(
    asset_id: int,
    asset: AssetUpdate,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return AssetService.update_asset(
        db,
        asset_id,
        asset
    )


@router.delete("/{asset_id}")
def delete_asset(
    asset_id: int,
    db: Session = Depends(get_db),
    user=Depends(admin_required)
):
    return AssetService.delete_asset(
        db,
        asset_id
    )