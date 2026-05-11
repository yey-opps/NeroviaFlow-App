# NéroviaFlow - IoT Leak Detection MVP 💧

NéroviaFlow is an intelligent, startup-grade platform crafted to monitor water flow via ESP32 hardware, automatically detect nighttime leaks using advanced temporal analysis, and provide instant insights through a modern glassmorphic dashboard.

## 🏗️ Architecture Stack
- **Database:** PostgreSQL (Containerized)
- **Backend:** Python FastAPI + SQLAlchemy + Pydantic + Bcrypt
- **Frontend:** React + Vite + TailwindCSS + Recharts
- **IoT Simulator:** Python (Requests)

---

## 🚀 Quick Start Guide (End-to-End)

To launch the full project from scratch on your Windows machine, you need **4 separate terminals**.

### Terminal 1: Database (PostgreSQL)
Ensure Docker Desktop is open and running, then execute:
```powershell
cd "c:\Users\ROG FLOW X16\.gemini\antigravity\scratch\neroviaflow"
docker-compose up -d
```

### Terminal 2: Backend API
Boot the Python brain, install its packages inside a safe virtual environment, seed the DB, and run the server.
```powershell
cd "c:\Users\ROG FLOW X16\.gemini\antigravity\scratch\neroviaflow\backend"
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
python scripts/seed.py
uvicorn app.main:app --reload --port 8000
```

### Terminal 3: Frontend Dashboard
Build and launch the React user interface.
```powershell
cd "c:\Users\ROG FLOW X16\.gemini\antigravity\scratch\neroviaflow\frontend"
npm install
npm run dev
```
👉 Open **http://localhost:5173**
**Login:** `admin@nerovia.com` / **Password:** `admin123`

### Terminal 4: Hardware Simulator (Test Leaks)
Once logged into the dashboard, open a final terminal to act as your ESP32 water sensor.
```powershell
cd "c:\Users\ROG FLOW X16\.gemini\antigravity\scratch\neroviaflow\backend"
.\venv\Scripts\activate

# Simulate normal flow (Healthy)
python scripts/simulate_esp32.py normal

# Trigger a leak (Critical)
python scripts/simulate_esp32.py leak
```
The warning banner will pop up in real-time on your dashboard within seconds.

---
*Built with ❤️ for Production-Ready Scalability*
