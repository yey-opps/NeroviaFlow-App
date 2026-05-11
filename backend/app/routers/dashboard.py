from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.all_schemas import DashboardResponse
from app.models.all_models import Site, Reading, Alert
from sqlalchemy import func

router = APIRouter()

@router.get("/{site_id}", response_model=DashboardResponse)
def get_dashboard(site_id: int, db: Session = Depends(get_db)):
    # Get active alerts count
    alerts_count = db.query(Alert).filter(Alert.site_id == site_id, Alert.resolved == False).count()
    
    # Get recent readings
    recent_readings = db.query(Reading).filter(Reading.site_id == site_id).order_by(Reading.timestamp.desc()).limit(15).all()
    
    current_flow = recent_readings[0].flow_lpm if recent_readings else 0.0
    
    # Compute mockup monthly consumption
    # Instead of complex aggregations for the MVP, use max volume of the month
    max_volume = db.query(func.max(Reading.volume_total_l)).filter(Reading.site_id == site_id).scalar() or 0.0
    
    return {
        "current_flow_lpm": current_flow,
        "monthly_consumption_m3": max_volume / 1000.0,
        "active_alerts_count": alerts_count,
        "system_status": "Warning" if alerts_count > 0 else "Normal",
        "recent_readings": recent_readings
    }
