"""Routes for answers resource."""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.schemes.Schemas import AnswerCreate, AnswerOut
from app.CRUD.QnA import create_answer, get_answer, delete_answer
from app.API.deps import get_db

router = APIRouter(tags=["answers"])


@router.post("/questions/{question_id}/answers/", response_model=AnswerOut, status_code=status.HTTP_201_CREATED)
def add_answer(question_id: int, payload: AnswerCreate, db: Session = Depends(get_db)):

    """Add answer to a question. If question does not exist -> 400."""

    ans = create_answer(db, question_id, payload)
    if ans is None:
        raise HTTPException(status_code=400, detail="Question does not exist")
    return ans


@router.get("/answers/{answer_id}", response_model=AnswerOut)
def get_answer_endpoint(answer_id: int, db: Session = Depends(get_db)):

    """Get answer by id."""
    a = get_answer(db, answer_id)
    if not a:
        raise HTTPException(status_code=404, detail="Answer not found")
    return a


@router.delete("/answers/{answer_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_answer_endpoint(answer_id: int, db: Session = Depends(get_db)):

    """Delete answer by id."""
    ok = delete_answer(db, answer_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Answer not found")
    return