from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.all_schemas import ReadingCreate, ReadingResponse
from app.models.all_models import Reading
from app.services.leak_detector import process_reading
from datetime import datetime, timezone

router = APIRouter()

@router.post("", response_model=ReadingResponse)
def create_reading(r_in: ReadingCreate, db: Session = Depends(get_db)):
    reading = Reading(
        site_id=r_in.site_id,
        flow_lpm=r_in.flow_lpm,
        volume_total_l=r_in.volume_total_l,
        timestamp=r_in.timestamp or datetime.now(timezone.utc).replace(tzinfo=None)
    )
    db.add(reading)
    db.commit()
    db.refresh(reading)
    
    process_reading(db, reading)
    db.refresh(reading)
    return reading

@router.get("/{site_id}", response_model=list[ReadingResponse])
def get_readings(site_id: int, db: Session = Depends(get_db)):
    return db.query(Reading).filter(Reading.site_id == site_id).order_by(Reading.timestamp.desc()).limit(100).all()
