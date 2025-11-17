"""FastAPI application entrypoint."""

from fastapi import FastAPI
from app.API import questions, answers
from app.db.base import Base
from app.db.session import engine
from app.core.config import settings

app = FastAPI(title="QnA API", version="1.0.0", description="Simple QnA service for test task")

Base.metadata.create_all(bind=engine)


app.include_router(questions.router)
app.include_router(answers.router)