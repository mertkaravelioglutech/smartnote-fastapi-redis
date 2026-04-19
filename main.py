from fastapi import FastAPI, Depends, Request
from sqlalchemy.orm import Session
from .database import engine, SessionLocal
from . import models, crud, cache

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="SmartNotes API")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Health
@app.get("/health")
def health():
    return {"status": "ok"}

# Create
@app.post("/notes")
def create_note(title: str, content: str, db: Session = Depends(get_db)):
    return crud.create_note(db, title, content)

# List + Cache
@app.get("/notes")
def read_notes(db: Session = Depends(get_db)):
    cached = cache.get_cache("notes")
    if cached:
        return {"cached": True, "data": cached}

    notes = crud.get_notes(db)
    cache.set_cache("notes", str(notes))
    return