from fastapi import APIRouter

from app.services.broker import broker

router = APIRouter()


@router.get("")
async def get_conveyor_status():
    return broker.subscribe("conveyor") or {"state": "OFF"}
