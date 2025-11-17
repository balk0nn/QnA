"""CRUD utilities for Question and Answer models.

Encapsulates DB operations and keeps endpoints thin.
"""
from typing import List, Optional
from sqlalchemy.orm import Session
from app.models.QnA import Question, Answer
from app.schemes.Schemas import QuestionCreate, AnswerCreate


# -----------------------
# Questions
# -----------------------

def create_question(db: Session, q: QuestionCreate) -> Question:
    """Create and persist a new Question.

    Args:
        db: DataBase session.
        q: QuestionCreate schema.

    Returns:
        The created Question ORM instance.
    """
    question = Question(text=q.text)
    db.add(question)
    db.commit()
    db.refresh(question)
    return question


def get_questions(db: Session) -> List[Question]:

    """Return list of questions sorted by creation time (newest first)."""

    return db.query(Question).order_by(Question.created_at.desc()).all()


def get_question(db: Session, question_id: int) -> Optional[Question]:

    """Get a single question by id, or None if not found."""

    return db.query(Question).filter(Question.id == question_id).first()


def delete_question(db: Session, question_id: int) -> bool:

    """Delete a question (and cascade delete answers).

    Returns:
        True if deleted, False if not found.
    """

    q = get_question(db, question_id)
    if not q:
        return False
    db.delete(q)
    db.commit()
    return True


# -----------------------
# Answers
# -----------------------
def create_answer(db: Session, question_id: int, a: AnswerCreate) -> Optional[Answer]:

    """Create answer for an existing question.

    Guard: returns None if question does not exist.

    Args:
        db: DB session.
        question_id: ID of question to answer.
        a: AnswerCreate schema.

    Returns:
        Created Answer or None.
    """

    q = get_question(db, question_id)
    if not q:
        return None
    answer = Answer(question_id=question_id, user_id=a.user_id, text=a.text)
    db.add(answer)
    db.commit()
    db.refresh(answer)
    return answer


def get_answer(db: Session, answer_id: int) -> Optional[Answer]:

    """Retrieve an answer by id."""

    return db.query(Answer).filter(Answer.id == answer_id).first()


def delete_answer(db: Session, answer_id: int) -> bool:

    """Delete an answer by id. Returns True if deleted."""
    
    a = get_answer(db, answer_id)
    if not a:
        return False
    db.delete(a)
    db.commit()
    return True