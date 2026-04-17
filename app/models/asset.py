from pydantic import BaseModel, ConfigDict, Field


class Asset(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str = Field(..., min_length=1)
    location: str = Field(..., min_length=1)
    status: str = Field(..., min_length=1)
    health: int = Field(..., ge=0, le=100)
