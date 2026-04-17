from fastapi import APIRouter

from app.services.broker import broker

router = APIRouter()


@router.get("")
async def get_robot_status():
    return broker.subscribe("robot") or {"action": "IDLE"}
