from fastapi import APIRouter

from app.services.broker import broker
from app.services.plc_cycle import plc_state

router = APIRouter()


@router.get("")
async def get_system_overview():
    return {
        "plc1_sensor": broker.subscribe("sensor") or {"temperature": 0, "object_detected": False},
        "plc2_conveyor": broker.subscribe("conveyor") or {"state": "OFF"},
        "plc3_robot": broker.subscribe("robot") or {"action": "IDLE"},
        "plc4_asset": {"assets": plc_state.list_assets()},
        "plc5_safety": broker.subscribe("safety") or {"alarm": False},
    }
