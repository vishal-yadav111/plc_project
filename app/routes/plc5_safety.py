from fastapi import APIRouter

from app.services.broker import broker

router = APIRouter()


@router.get("")
async def get_safety_status():
    return broker.subscribe("safety") or {"alarm": False}
