from sqlalchemy.orm import Session
from . import models

def create_note(db: Session, title: str, content: str):
    note = models.Note(title=title, content=content)
    db.add(note)
    db.commit()
    db.refresh(note)
    return note

def get_notes(db: Session):
    return db.query(models.Note).all()

def search_notes(db: Session, keyword: str):
    return db.query(models.Note).filter(models.Note.title.contains(keyword)).all()