from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import engine, get_db, Base
from app.models import Note, AIHistory
from app.schemas import (
    NoteCreate,
    NoteUpdate,
    NoteResponse,
    AskRequest,
    AskResponse
)
from app.ai import ask_ai


# Create database tables
Base.metadata.create_all(bind=engine)

# Create FastAPI application
app = FastAPI(
    title="Local AI CRUD API",
    description="FastAPI with SQLite and Ollama Llama",
    version="1.0"
)


# HOME PAGE
@app.get("/")
def home():
    return {"message": "Local AI API is running!"}


# CREATE NOTE - POST
@app.post("/notes", response_model=NoteResponse)
def create_note(
    note: NoteCreate,
    db: Session = Depends(get_db)
):
    new_note = Note(
        title=note.title,
        content=note.content
    )

    db.add(new_note)
    db.commit()
    db.refresh(new_note)

    return new_note


# GET ALL NOTES
@app.get("/notes")
def get_notes(db: Session = Depends(get_db)):
    return db.query(Note).all()


# GET SINGLE NOTE
@app.get("/notes/{note_id}")
def get_note(
    note_id: int,
    db: Session = Depends(get_db)
):
    note = db.query(Note).filter(
        Note.id == note_id
    ).first()

    if not note:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    return note


# UPDATE NOTE - PUT
@app.put("/notes/{note_id}")
def update_note(
    note_id: int,
    updated_note: NoteUpdate,
    db: Session = Depends(get_db)
):
    note = db.query(Note).filter(
        Note.id == note_id
    ).first()

    if not note:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    note.title = updated_note.title
    note.content = updated_note.content

    db.commit()
    db.refresh(note)

    return note


# DELETE NOTE
@app.delete("/notes/{note_id}")
def delete_note(
    note_id: int,
    db: Session = Depends(get_db)
):
    note = db.query(Note).filter(
        Note.id == note_id
    ).first()

    if not note:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    db.delete(note)
    db.commit()

    return {
        "message": "Note deleted successfully"
    }


# ASK LOCAL AI
@app.post("/ai/ask", response_model=AskResponse)
async def ai_ask(
    request: AskRequest,
    db: Session = Depends(get_db)
):
    try:
        answer = await ask_ai(request.question)

    except Exception as error:
        raise HTTPException(
            status_code=502,
            detail=f"AI service error: {str(error)}"
        )

    history = AIHistory(
        question=request.question,
        answer=answer
    )

    db.add(history)
    db.commit()

    return {
        "question": request.question,
        "answer": answer
    }


# VIEW AI HISTORY
@app.get("/ai/history")
def get_ai_history(db: Session = Depends(get_db)):
    return db.query(AIHistory).all()
