from fastapi import APIRouter
import random
from app.models.sensor import SensorData
from app.services.broker import broker

router = APIRouter()


@router.post("/send")
async def send_sensor(data: SensorData):
    broker.publish("sensor", data.model_dump())
    return {"message": "Sensor data accepted", "sensor": data.model_dump()}

@router.get("/random")
async def random_sensor():
    data = {
        "temperature": random.randint(20, 100),
        "object_detected": random.choice([True, False])
    }

    broker.publish("sensor", data)
    return {"generated": data}
    