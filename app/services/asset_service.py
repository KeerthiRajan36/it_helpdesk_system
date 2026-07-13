from sqlalchemy.orm import Session

from app.exceptions.custom_exception import AssetNotFoundException
from app.models.asset import Asset

from app.schemas.asset import AssetCreate
from app.schemas.asset import AssetUpdate


class AssetService:

    @staticmethod
    def create_asset(db: Session, asset: AssetCreate):

        exists = db.query(Asset).filter(
            Asset.asset_tag == asset.asset_tag
        ).first()

        if exists:
            raise Exception("Asset Tag Already Exists")

        serial = db.query(Asset).filter(
            Asset.serial_number == asset.serial_number
        ).first()

        if serial:
            raise Exception("Serial Number Already Exists")

        db_asset = Asset(**asset.model_dump())

        db.add(db_asset)
        db.commit()
        db.refresh(db_asset)

        return db_asset

    @staticmethod
    def get_assets(db: Session):

        return db.query(Asset).all()

    @staticmethod
    def get_asset(db: Session, asset_id: int):

        asset = db.query(Asset).filter(
            Asset.id == asset_id
        ).first()

        if not asset:
            raise AssetNotFoundException()

        return asset

    @staticmethod
    def update_asset(
        db: Session,
        asset_id: int,
        asset: AssetUpdate
    ):

        db_asset = db.query(Asset).filter(
            Asset.id == asset_id
        ).first()

        if not db_asset:
            raise AssetNotFoundException()

        data = asset.model_dump(exclude_unset=True)

        for key, value in data.items():
            setattr(db_asset, key, value)

        db.commit()
        db.refresh(db_asset)

        return db_asset

    @staticmethod
    def delete_asset(
        db: Session,
        asset_id: int
    ):

        asset = db.query(Asset).filter(
            Asset.id == asset_id
        ).first()

        if not asset:
            raise AssetNotFoundException()

        db.delete(asset)

        db.commit()

        return {
            "message": "Asset Deleted Successfully"
        }