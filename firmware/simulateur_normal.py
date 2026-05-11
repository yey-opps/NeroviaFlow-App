import requests
import time
import random

API_URL = "http://localhost:3000/readings"
SITE_ID = 1

print("🟢 Démarrage du simulateur NORMAL...")
print("Envoi de données régulières ('sensor_value' entre 40 et 60).")

try:
    while True:
        # Generate a normal value (e.g. pressure or flow)
        value = round(random.uniform(40.0, 60.0), 2)
        payload = {
            "site_id": SITE_ID,
            "sensor_value": value
        }
        
        try:
            response = requests.post(API_URL, json=payload)
            if response.status_code == 201:
                print(f"✅ OK - Donnée envoyée : {value}")
            else:
                print(f"❌ Erreur API : {response.status_code} - {response.text}")
        except requests.exceptions.ConnectionError:
            print("⏳ En attente de connexion au backend sur http://localhost:3000...")
            
        time.sleep(2)
        
except KeyboardInterrupt:
    print("\nSimulateur arrêté par l'utilisateur.")
