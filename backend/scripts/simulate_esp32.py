import sys
import os
import time
import random
import requests
from datetime import datetime, timezone, timedelta

API_URL = "http://localhost:8000/api/readings"
SITE_ID = 1

def send_reading(flow_lpm: float, is_leak_mode: bool = False):
    dt = datetime.now(timezone.utc).replace(tzinfo=None)
    
    # Pour que la détection nocturne marche tout en gardant l'ordre chronologique :
    # On décale toujours l'heure à 2h du matin, mais la minute/seconde continue de s'écouler normalement.
    hour_offset = dt.hour - 2
    dt = dt - timedelta(hours=hour_offset)

    payload = {
        "site_id": SITE_ID,
        "flow_lpm": flow_lpm,
        "volume_total_l": random.uniform(100.0, 500.0),
        "timestamp": dt.isoformat()
    }
    
    try:
        response = requests.post(API_URL, json=payload)
        if response.status_code in [200, 201]:
            print(f"✅ Sent: {flow_lpm} L/min (Time: {dt.strftime('%H:%M:%S')})")
        else:
            print(f"❌ Error API: {response.status_code} - {response.text}")
    except requests.exceptions.ConnectionError:
        print("⏳ Waiting for API at localhost:8000...")

if __name__ == "__main__":
    mode = "normal"
    if len(sys.argv) > 1 and sys.argv[1] == "leak":
        mode = "leak"

    print(f"🔧 Starting ESP32 Simulator in {mode.upper()} mode")
    print("Sending requests to " + API_URL)

    try:
        while True:
            if mode == "normal":
                flow = round(random.uniform(0.01, 0.1), 3)
            else:
                flow = round(random.uniform(0.5, 1.2), 3)
            
            send_reading(flow, mode == "leak")
            time.sleep(2)
    except KeyboardInterrupt:
        print("\nSimulator stopped.")
