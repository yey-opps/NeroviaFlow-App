import os
from fastapi import APIRouter, Depends
from app.routers import auth, readings, alerts, sites, dashboard

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(readings.router, prefix="/readings", tags=["readings"])
api_router.include_router(alerts.router, prefix="/alerts", tags=["alerts"])
api_router.include_router(sites.router, prefix="/sites", tags=["sites"])
api_router.include_router(dashboard.router, prefix="/dashboard", tags=["dashboard"])
