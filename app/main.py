from dotenv import load_dotenv
load_dotenv() # loads .env before DB connects

from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.db.deps import get_db

from app.db.session import engine
from app.db.base import Base
from app.models.goals import Goals  # IMPORTANT: registers Goal with Base

from app.api.goals import router as goals_router

app = FastAPI(title="AI Company Copilot", version="0.1.0")

app.include_router(goals_router)


# ✅ create tables (Phase 2 MVP approach)
Base.metadata.create_all(bind=engine)

@app.get("/health")
def health_check():
    return {"status" :"Ok" }

@app.get("/debug/db")
def debug_db(db: Session = Depends(get_db)):
    val = db.execute(text("SELECT 1")).scalar_one()
    return {"db_ok": True, "select_1": val}