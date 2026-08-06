from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List
from database import get_db
from schemas.book_schema import BookCreateSchema, BookUpdateSchema, BookResponseSchema
from services.book_service import (
    get_all_books, get_book_by_id, create_book, update_book, delete_book,
    search_books, get_borrow_warning, get_top_borrowed
)

router = APIRouter(prefix="/api/v1/books", tags=["Book Controller"])

@router.get("/", response_model=List[BookResponseSchema])
def get_books(db: Session = Depends(get_db)):
    return get_all_books(db)

@router.get("/search", response_model=List[BookResponseSchema])
def search_books_endpoint(query: str = Query(..., description="Từ khóa tìm kiếm"), db: Session = Depends(get_db)):
    return search_books(db, query)

@router.get("/borrow-warning", response_model=List[BookResponseSchema])
def borrow_warning_endpoint(threshold: int = Query(5, description="Ngưỡng cảnh báo"), db: Session = Depends(get_db)):
    return get_borrow_warning(db, threshold)

@router.get("/top-borrowed", response_model=List[BookResponseSchema])
def top_borrowed_endpoint(limit: int = Query(5, description="Số lượng sách top"), db: Session = Depends(get_db)):
    return get_top_borrowed(db, limit)

@router.get("/{book_id}", response_model=BookResponseSchema)
def get_book(book_id: int, db: Session = Depends(get_db)):
    db_book = get_book_by_id(db, book_id)
    if db_book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return db_book

@router.post("/", response_model=BookResponseSchema, status_code=status.HTTP_201_CREATED)
def create_books(book: BookCreateSchema, db: Session = Depends(get_db)):
    return create_book(db, book)

@router.put("/{book_id}", response_model=BookResponseSchema)
def update_books(book_id: int, book: BookUpdateSchema, db: Session = Depends(get_db)):
    db_book = update_book(db, book_id, book)
    if db_book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return db_book

@router.delete("/{book_id}")
def delete_books(book_id: int, db: Session = Depends(get_db)):
    db_book = delete_book(db, book_id)
    if db_book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return db_book