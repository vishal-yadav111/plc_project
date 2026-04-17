"""API routes for PLC modules."""

from app.routes import (
    plc1_sensor,
    plc2_conveyor,
    plc3_robot,
    plc4_asset,
    plc5_safety,
    plc6_master,
)

__all__ = [
    "plc1_sensor",
    "plc2_conveyor",
    "plc3_robot",
    "plc4_asset",
    "plc5_safety",
    "plc6_master",
]
