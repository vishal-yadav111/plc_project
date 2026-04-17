from pydantic import BaseModel, ConfigDict, Field


class SensorData(BaseModel):
    model_config = ConfigDict(extra="forbid")

    temperature: float = Field(..., ge=0, le=100)
    object_detected: bool
