import requests
import time
import random

API_URL = "http://localhost:3000/readings"
SITE_ID = 1

print("🔴 Démarrage du simulateur FUITE...")
print("Envoi de données ANORMALES ('sensor_value' > 100) pour déclencher une ALERTE.")

try:
    while True:
        # Generate an abnormal value simulating a leak/burst
        value = round(random.uniform(110.0, 150.0), 2)
        payload = {
            "site_id": SITE_ID,
            "sensor_value": value
        }
        
        try:
            response = requests.post(API_URL, json=payload)
            if response.status_code == 201:
                print(f"⚠️ DANGER - Donnée anormale envoyée : {value}")
            else:
                print(f"❌ Erreur API : {response.status_code} - {response.text}")
        except requests.exceptions.ConnectionError:
            print("⏳ En attente de connexion au backend sur http://localhost:3000...")
            
        time.sleep(2)
        
except KeyboardInterrupt:
    print("\nSimulateur arrêté par l'utilisateur.")
