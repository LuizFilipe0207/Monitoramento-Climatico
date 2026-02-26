from sqlalchemy.orm import Session
from . import models

def save_weather(db: Session, data):
    weather = models.Weather(
        Cidade=data["name"],
        Temperatura=data["main"]["temp"],
        Sensacao_Termica=data["main"]["feels_like"],
        Humidade=data["main"]["humidity"],
        Descricao=data["weather"][0]["description"]
    )
    db.add(weather)
    db.commit()
    db.refresh(weather)
    return weather

def get_history(db: Session):
    return db.query(models.Weather).all()