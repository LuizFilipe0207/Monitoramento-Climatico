from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime
from .database import Base

class Weather(Base):
    __tablename__ = "weather"

    id = Column(Integer, primary_key=True, index=True)
    Cidade = Column(String)
    Temperatura = Column(Float)
    Sensacao_Termica = Column(Float)
    Humidade = Column(Integer)
    Descricao = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)