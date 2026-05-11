from sqlalchemy.orm import Session
from app.models.all_models import Reading, Alert
from datetime import time, datetime

def is_night_time(dt: datetime) -> bool:
    return time(1, 0) <= dt.time() <= time(4, 0)

def detect_leak(db: Session, site_id: int):
    # Check last two readings for this site
    last_two = db.query(Reading).filter(Reading.site_id == site_id).order_by(Reading.timestamp.desc()).limit(2).all()
    if len(last_two) < 2:
        return
        
    r1, r2 = last_two[0], last_two[1]
    
    if r1.anomaly and r2.anomaly:
        # Avoid duplicate alerts for same site
        active_alert = db.query(Alert).filter(Alert.site_id == site_id, Alert.resolved == False).first()
        if not active_alert:
            new_alert = Alert(
                site_id=site_id,
                type="leak",
                abnormal_flow=r1.flow_lpm
            )
            db.add(new_alert)
            db.commit()

def process_reading(db: Session, reading: Reading):
    night = is_night_time(reading.timestamp)
    reading.is_night = night
    
    # Basic threshold logic
    if night and reading.flow_lpm > 0.3:
        reading.anomaly = True
    else:
        reading.anomaly = False
        
    db.commit()
    detect_leak(db, reading.site_id)
