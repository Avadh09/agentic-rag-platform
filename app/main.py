from dotenv import load_dotenv
load_dotenv() # loads .env before DB connects

from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.db.deps import get_db

app = FastAPI(title="AI Company Copilot", version="0.1.0")

@app.get("/health")
def health_check():
    return {"status" :"Ok" }

@app.get("/debug/db")
def debug_db(db: Session = Depends(get_db)):
    val = db.execute(text("SELECT 1")).scalar_one()
    return {"db_ok": True, "select_1": val}