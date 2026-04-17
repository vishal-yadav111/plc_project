from pydantic import BaseModel, ConfigDict


class Settings(BaseModel):
    model_config = ConfigDict(frozen=True)

    app_name: str = "Distributed PLC Asset Management"
    version: str = "1.0.0"
    plc_cycle_interval_seconds: float = 5


settings = Settings()
