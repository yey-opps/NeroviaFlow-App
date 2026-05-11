import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database import SessionLocal, engine
from app.models.all_models import Base, User, Client, Site, Reading, Alert
from app.core.security import get_password_hash
from datetime import datetime, timedelta, timezone
from sqlalchemy import text

def seed_db():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()

    # Clear old data and reset sequence IDs to 1
    db.execute(text("TRUNCATE TABLE alerts, readings, users, sites, clients RESTART IDENTITY CASCADE"))
    db.commit()
    
    client = Client(name="Acme Hotels", email="contact@acme.com", phone="123456789")
    db.add(client)
    db.commit()
    db.refresh(client)

    site = Site(name="Grand Hotel Paris", address="10 rue de la Paix", client_id=client.id, api_key="hotel-123")
    db.add(site)
    db.commit()
    db.refresh(site)

    admin = User(email="admin@nerovia.com", hashed_password=get_password_hash("admin123"), role="admin")
    client_user = User(email="client@nerovia.com", hashed_password=get_password_hash("client123"), role="client", site_id=site.id)
    
    db.add(admin)
    db.add(client_user)
    db.commit()

    # Add Normal readings
    base_time = datetime.now(timezone.utc).replace(tzinfo=None) - timedelta(days=1)
    for i in range(10):
         reading = Reading(
             site_id=site.id,
             flow_lpm=0.05,
             volume_total_l=(i * 10),
             timestamp=base_time + timedelta(hours=i),
             is_night=False,
             anomaly=False
         )
         db.add(reading)
    
    # Add Anomalous night readings
    night_time = datetime.now(timezone.utc).replace(tzinfo=None).replace(hour=2, minute=0, second=0) 
    for i in range(3):
         reading = Reading(
             site_id=site.id,
             flow_lpm=0.8,
             volume_total_l=(100 + i * 20),
             timestamp=night_time + timedelta(minutes=i*10),
             is_night=True,
             anomaly=True
         )
         db.add(reading)
         
    # Add Alert
    alert = Alert(
         site_id=site.id,
         type="leak",
         abnormal_flow=0.8,
         estimated_loss_l=50.0,
         resolved=False
    )
    db.add(alert)
    db.commit()

    print("Database seeded with sample users (admin@nerovia.com / admin123) and sample leak data!")
    db.close()

if __name__ == "__main__":
    seed_db()
