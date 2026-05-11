from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.all_schemas import SiteResponse
from app.models.all_models import Site

router = APIRouter()

@router.get("/", response_model=list[SiteResponse])
def get_sites(db: Session = Depends(get_db)):
    return db.query(Site).all()
