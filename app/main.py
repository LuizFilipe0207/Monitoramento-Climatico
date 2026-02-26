from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from .database import SessionLocal, engine, Base
from . import crud, weather_service

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Weather API")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/weather")
def get_weather(Cidade: str, db: Session = Depends(get_db)):
    data = weather_service.get_weather_from_api(Cidade)
    saved = crud.save_weather(db, data)
    return saved

@app.get("/weather/history")
def weather_history(db: Session = Depends(get_db)):
    return crud.get_history(db)