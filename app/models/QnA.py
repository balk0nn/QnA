"""ORM models for QnA service.

Defines Question and Answer models with cascade delete behavior.
"""
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship
from app.db.base import Base


class Question(Base):
    """A question posted to the service.

    Attributes:
        id: Primary key.
        text: The question.
        created_at: Timestamp of creation.
        answers: Posted answers (for cascade deletion).
    """
    __tablename__ = "questions"

    id = Column(Integer, primary_key=True, index=True)
    text = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # Relationship: cascade deletes answers when question is deleted.
    answers = relationship(
        "Answer",
        back_populates="question",
        cascade="all, delete-orphan",
        passive_deletes=True,
    )


class Answer(Base):
    """An answer to a question.

    Attributes:
        id: Primary key.
        question_id: Foreign Kry to questions.id with ON DELETE CASCADE.
        user_id: Identifier of the user.
        text: Content of the answer.
        created_at: Timestamp of creation (DB server default).
    """
    __tablename__ = "answers"

    id = Column(Integer, primary_key=True, index=True)
    question_id = Column(Integer, ForeignKey("questions.id", ondelete="CASCADE"), nullable=False, index=True)
    user_id = Column(String(50), nullable=False)
    text = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

    # Reference to parent question
    question = relationship("Question", back_populates="answers")