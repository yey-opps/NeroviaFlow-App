from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

# Users
class UserCreate(BaseModel):
    email: EmailStr
    password: str
    role: str = "client"
    site_id: Optional[int] = None

class UserLogin(BaseModel):
    email: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

# Readings
class ReadingBase(BaseModel):
    flow_lpm: float
    volume_total_l: Optional[float] = 0.0

class ReadingCreate(ReadingBase):
    site_id: int
    timestamp: Optional[datetime] = None

class ReadingResponse(ReadingBase):
    id: int
    site_id: int
    timestamp: datetime
    is_night: bool
    anomaly: bool
    class Config:
        from_attributes = True

# Alerts
class AlertResponse(BaseModel):
    id: int
    site_id: int
    timestamp: datetime
    type: str
    abnormal_flow: Optional[float]
    estimated_loss_l: Optional[float]
    resolved: bool
    resolved_at: Optional[datetime]
    class Config:
        from_attributes = True

# Sites
class SiteBase(BaseModel):
    name: str
    address: Optional[str]
    client_id: int
    status: str = "active"

class SiteResponse(SiteBase):
    id: int
    api_key: str
    class Config:
        from_attributes = True

# Dashboard
class DashboardResponse(BaseModel):
    current_flow_lpm: float
    monthly_consumption_m3: float
    active_alerts_count: int
    system_status: str
    recent_readings: List[ReadingResponse]
