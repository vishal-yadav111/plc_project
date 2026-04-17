from __future__ import annotations

import asyncio
import random
from datetime import datetime
from threading import RLock
from typing import Any

from app.core.config import settings
from app.models.asset import Asset
from app.services.broker import broker


class PLCState:
    def __init__(self) -> None:
        self._lock = RLock()
        self._assets: dict[str, Asset] = {}

    def add_asset(self, asset: Asset) -> None:
        with self._lock:
            self._assets[asset.id] = asset

    def list_assets(self) -> list[dict[str, Any]]:
        with self._lock:
            return [asset.model_dump() for asset in self._assets.values()]


plc_state = PLCState()


def _generate_sensor_sample() -> dict[str, Any]:
    return {
        "temperature": round(random.uniform(0, 100), 2),
        "object_detected": random.choice([True, False]),
    }


def _print_simulation_cycle(
    sensor: dict[str, Any], conveyor_state: str, robot_action: str, safety_alarm: bool
) -> None:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    condition = "OBJECT_DETECTED" if sensor["object_detected"] else "NO_OBJECT"
    safety_label = "ALARM_ON" if safety_alarm else "ALARM_OFF"

    print(
        "\n"
        f"[{timestamp}] SIMULATION CYCLE\n"
        f"PLC1 SENSOR   | temp={sensor['temperature']}C  object_detected={sensor['object_detected']}\n"
        f"PLC2 CONVEYOR | state={conveyor_state}  condition={condition}\n"
        f"PLC3 ROBOT    | action={robot_action}  condition={condition}\n"
        f"PLC5 SAFETY   | status={safety_label}  condition=temp>{70} => {sensor['temperature'] > 70}",
        flush=True,
    )


async def plc_cycle_loop() -> None:
    while True:
        sensor = _generate_sensor_sample()
        broker.publish("sensor", sensor)

        object_detected = bool(sensor.get("object_detected", False))
        temperature = float(sensor.get("temperature", 0))

        conveyor_state = "ON" if object_detected else "OFF"
        robot_action = "PICK" if object_detected else "IDLE"
        safety_alarm = temperature > 70

        broker.publish("conveyor", {"state": conveyor_state})
        broker.publish("robot", {"action": robot_action})
        broker.publish("safety", {"alarm": safety_alarm})

        _print_simulation_cycle(sensor, conveyor_state, robot_action, safety_alarm)

        await asyncio.sleep(settings.plc_cycle_interval_seconds)
