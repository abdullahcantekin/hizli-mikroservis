from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional, List

app = FastAPI()

class Book(BaseModel):
    id: Optional[int] = None
    title: str
    author: str

db: List[Book] = []

@app.get("/")
def read_root():
    return {"Durum": "Calisiyor", "Mesaj": "Mikro Servis Canlida!"}

@app.get("/books", response_model=List[Book])
def get_books():
    return db

@app.post("/books", response_model=Book)
def create_book(book: Book):
    book.id = len(db) + 1
    db.append(book)
    return book

@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in db:
        if book.id == book_id:
            return book
        raise HTTPException(status_code=404, detail="Kitap bulunamadi")