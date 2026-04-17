from __future__ import annotations

import asyncio
from contextlib import asynccontextmanager, suppress

from fastapi import FastAPI

from app.core.config import settings
from app.routes import plc1_sensor, plc2_conveyor, plc3_robot, plc4_asset, plc5_safety, plc6_master
from app.services.plc_cycle import plc_cycle_loop


@asynccontextmanager
async def lifespan(_: FastAPI):
    cycle_task = asyncio.create_task(plc_cycle_loop())
    try:
        yield
    finally:
        cycle_task.cancel()
        with suppress(asyncio.CancelledError):
            await cycle_task


app = FastAPI(title=settings.app_name, version=settings.version, lifespan=lifespan)

app.include_router(plc1_sensor.router, prefix="/plc1", tags=["PLC1 Sensor Data Input"])
app.include_router(plc2_conveyor.router, prefix="/plc2", tags=["PLC2 Conveyor Control"])
app.include_router(plc3_robot.router, prefix="/plc3", tags=["PLC3 Robot Control"])
app.include_router(plc4_asset.router, prefix="/plc4", tags=["PLC4 Asset Management"])
app.include_router(plc5_safety.router, prefix="/plc5", tags=["PLC5 Safety System"])
app.include_router(plc6_master.router, prefix="/plc6", tags=["PLC6 Master Controller"])


@app.get("/")
async def root():
    return {"message": "Distributed PLC Asset Management System is running"}
