from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.all_schemas import AlertResponse
from app.models.all_models import Alert
from datetime import datetime, timezone

router = APIRouter()

@router.get("/{site_id}", response_model=list[AlertResponse])
def get_alerts(site_id: int, db: Session = Depends(get_db)):
    return db.query(Alert).filter(Alert.site_id == site_id).order_by(Alert.timestamp.desc()).all()

@router.patch("/{alert_id}/resolve", response_model=AlertResponse)
def resolve_alert(alert_id: int, db: Session = Depends(get_db)):
    alert = db.query(Alert).filter(Alert.id == alert_id).first()
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
        
    alert.resolved = True
    alert.resolved_at = datetime.now(timezone.utc).replace(tzinfo=None)
    db.commit()
    db.refresh(alert)
    return alert
