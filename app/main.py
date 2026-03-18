from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routers import incidents
from .models import Base

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="OpsPilot - Incident Triage + Runbook Assistant")

# Configure CORS
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://0.0.0.0:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(incidents.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to OpsPilot API"}
