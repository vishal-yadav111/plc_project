from fastapi import APIRouter

from app.models.asset import Asset
from app.services.plc_cycle import plc_state

router = APIRouter()


@router.post("")
async def add_asset(asset: Asset):
    plc_state.add_asset(asset)
    return {"message": "Asset added", "asset": asset.model_dump()}


@router.get("")
async def list_assets():
    return {"assets": plc_state.list_assets()}
