from pydantic import BaseModel
from datetime import datetime

class WeatherResponse(BaseModel):
    Cidade: str
    Temperatura: float
    Sensacao_Termica: float
    Humidade: int
    Descricao: str

class WeatherHistory(WeatherResponse):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True