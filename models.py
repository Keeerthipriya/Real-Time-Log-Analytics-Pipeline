from sqlalchemy import Column, Integer, Float, String
from db import Base


class Log(Base):
    __tablename__ = "logs"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(Float, index=True)
    level = Column(String, index=True)
    service = Column(String, index=True)
    response_time = Column(Integer, index=True)
