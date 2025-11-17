"""Routes for questions resource."""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.schemes.Schemas import QuestionCreate, QuestionOut
from app.CRUD.QnA import create_question, get_questions, get_question, delete_question
from app.API.deps import get_db

router = APIRouter(prefix="/questions", tags=["questions"])


@router.get("/", response_model=List[QuestionOut])
def list_questions(db: Session = Depends(get_db)):

    """List all questions.

    Returns:
        List[QuestionOut]: list of questions with nested answers.
    """
    return get_questions(db)


@router.post("/", response_model=QuestionOut, status_code=status.HTTP_201_CREATED)
def create_new_question(payload: QuestionCreate, db: Session = Depends(get_db)):

    """Create a new question.

    Validates input via Pydantic schema.
    """
    return create_question(db, payload)


@router.get("/{question_id}", response_model=QuestionOut)
def get_question_with_answers(question_id: int, db: Session = Depends(get_db)):

    """Get question by id along with its answers."""
    q = get_question(db, question_id)
    if not q:
        raise HTTPException(status_code=404, detail="Question not found")
    return q


@router.delete("/{question_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_question(question_id: int, db: Session = Depends(get_db)):

    """Delete a question and its answers (cascade)."""
    ok = delete_question(db, question_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Question not found")
    return