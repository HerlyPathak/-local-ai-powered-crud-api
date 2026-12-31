from pydantic import BaseModel


# Schema for creating a note
class NoteCreate(BaseModel):
    title: str
    content: str


# Schema for updating a note
class NoteUpdate(BaseModel):
    title: str
    content: str


# Schema for displaying a note
class NoteResponse(BaseModel):
    id: int
    title: str
    content: str

    class Config:
        from_attributes = True


# Schema for asking AI
class AskRequest(BaseModel):
    question: str


# Schema for AI response
class AskResponse(BaseModel):
    question: str
    answer: str
