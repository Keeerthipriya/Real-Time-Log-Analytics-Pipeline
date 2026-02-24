from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from typing import List

from db import SessionLocal, init_db
from models import Log
from pydantic import BaseModel

app = FastAPI(title="Log Analytics API")


class LogCreate(BaseModel):
    timestamp: float
    level: str
    service: str
    response_time: int


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.on_event("startup")
def startup():
    init_db()


@app.post("/logs", response_model=dict)
def create_log(log: LogCreate, db: Session = Depends(get_db)):
    db_log = Log(**log.dict())
    db.add(db_log)
    db.commit()
    db.refresh(db_log)
    return {"id": db_log.id}


@app.get("/logs", response_model=List[dict])
def read_logs(limit: int = 100, db: Session = Depends(get_db)):
    rows = db.query(Log).order_by(Log.timestamp.desc()).limit(limit).all()
    return [
        {
            "id": r.id,
            "timestamp": r.timestamp,
            "level": r.level,
            "service": r.service,
            "response_time": r.response_time,
        }
        for r in rows
    ]
