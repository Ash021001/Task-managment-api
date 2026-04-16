from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database.session import engine, Base
from routers import auth, tasks

# Create all DB tables on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task Management API", version="4.0.0")

# Allow the frontend (running on port 8001) to talk to the API (port 8000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8001"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers — this is all main.py does now
app.include_router(auth.router)
app.include_router(tasks.router)
