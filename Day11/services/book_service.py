from sqlalchemy.orm import Session
from sqlalchemy import or_
from models.book_model import BookModel
from schemas.book_schema import BookCreateSchema, BookUpdateSchema

def get_all_books(db: Session):
    return db.query(BookModel).all()

def get_book_by_id(db: Session, book_id: int):
    return db.query(BookModel).filter(BookModel.id == book_id).first()

def create_book(db: Session, book: BookCreateSchema):
    db_book = BookModel(**book.model_dump())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

def update_book(db: Session, book_id: int, book: BookUpdateSchema):
    db_book = get_book_by_id(db, book_id)
    if db_book:
        update_data = book.model_dump(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_book, key, value)
        db.commit()
        db.refresh(db_book)
    return db_book

def delete_book(db: Session, book_id: int):
    db_book = get_book_by_id(db, book_id)
    if db_book:
        db.delete(db_book)
        db.commit()
        return db_book
    return None

def search_books(db: Session, query: str):
    search_query = f"%{query}%"
    return db.query(BookModel).filter(
        or_(
            BookModel.title.ilike(search_query),
            BookModel.author.ilike(search_query),
            BookModel.category.ilike(search_query)
        )
    ).all()

def get_borrow_warning(db: Session, threshold: int):
    return db.query(BookModel).filter(BookModel.available_quantity <= threshold).all()

def get_top_borrowed(db: Session, limit: int):
    return db.query(BookModel).order_by(BookModel.borrow_count.desc()).limit(limit).all()