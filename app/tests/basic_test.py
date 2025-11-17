"""Integration tests covering main QnA features."""

import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.db.base import Base
from app.db.session import engine

client = TestClient(app)


@pytest.fixture(autouse=True, scope="module")
def create_schema():

    """Create DB schema for tests and drop after tests"""

    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


def test_create_question_and_answer_flow():

    """End-to-end:
    1) create question
    2) create answer
    3) get question with answers
    4) delete answer
    5) delete question
    """

    # Create question
    r = client.post("/questions/", json={"text": "Тестовый вопрос?"})
    assert r.status_code == 201, r.text
    q = r.json()
    qid = q["id"]

    # Create answer
    r2 = client.post(f"/questions/{qid}/answers/", json={"user_id": "user-1", "text": "Ответ 1"})
    assert r2.status_code == 201, r2.text
    a = r2.json()
    assert a["question_id"] == qid

    # Get question with answers
    r3 = client.get(f"/questions/{qid}")
    assert r3.status_code == 200, r3.text
    body = r3.json()
    assert isinstance(body.get("answers"), list)
    assert len(body["answers"]) == 1

    # Delete answer
    r4 = client.delete(f"/answers/{a['id']}")
    assert r4.status_code == 204, r4.text

    # Delete question
    r5 = client.delete(f"/questions/{qid}")
    assert r5.status_code == 204, r5.text
