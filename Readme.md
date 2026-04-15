# 🚀 Nexora Pulse Backend (FastAPI)

## 📌 Overview
This is the backend service for **Nexora Pulse**, built using FastAPI.  
It provides APIs for authentication, organization (workspace) management, surveys, responses, and analytics.

---

## 🛠 Tech Stack
- FastAPI
- PostgreSQL
- SQLAlchemy (ORM)
- JWT Authentication (python-jose)
- Passlib (bcrypt hashing)
- Uvicorn (ASGI server)

---

## 📂 Modules Implemented

- 🔐 Authentication (JWT login)
- 🏢 Organization (workspace creation)
- 👥 Team Management (invite users)
- 📊 Surveys (create, update, delete, list)
- ❓ Questions (add & fetch)
- 📝 Responses (submit answers)
- 🌐 Public APIs (access survey without login)
- 📈 Analytics (survey insights)

---
## ⚙️ Setup Instructions

### 1️⃣ Clone the repository
```bash
git clone https://github.com/axiora-core-tech/nexora-pulse.git
cd Nexora_Pulse_backend
```
2️⃣ Create virtual environment
python -m venv venv
Activate environment
Windows
venv\Scripts\activate
Mac/Linux
source venv/bin/activate
3️⃣ Install dependencies
pip install -r requirements.txt
4️⃣ Configure environment variables
Create a .env file:
DATABASE_URL=postgresql://username:password@localhost:5432/nexora
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
5️⃣ Run the server
uvicorn app.main:app --reload
📌 API Documentation
Open in browser:
http://127.0.0.1:8000/docs

