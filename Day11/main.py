from fastapi import FastAPI
from database import engine, Base, SessionLocal
from routers.book_router import router as book_router
from models.book_model import BookModel

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Library Management API")

app.include_router(book_router)