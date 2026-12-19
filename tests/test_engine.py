import pytest

from socratic_engine import METHOD, SocraticEngine


def test_runs_complete_socratic_sequence():
    engine = SocraticEngine()
    session = engine.begin("Solve task", "The answer is correct.")
    stages = []
    for index in range(len(METHOD)):
        question = engine.question(session)
        stages.append(question.stage)
        session = engine.respond(session, f"Response {index}")
    assert session.complete
    assert tuple(stages) == tuple(stage.name for stage in METHOD)
    assert len(session.answers) == 10


def test_question_order_is_deterministic():
    engine = SocraticEngine()
    session = engine.begin("Task", "Claim")
    assert engine.question(session).stage == "clarification"
    session = engine.respond(session, "A precise claim")
    assert engine.question(session).stage == "definition"


def test_rejects_empty_inputs():
    engine = SocraticEngine()
    with pytest.raises(ValueError):
        engine.begin("", "Claim")
    with pytest.raises(ValueError):
        engine.begin("Task", " ")


def test_rejects_empty_response():
    engine = SocraticEngine()
    session = engine.begin("Task", "Claim")
    with pytest.raises(ValueError):
        engine.respond(session, " ")


def test_cannot_advance_completed_session():
    engine = SocraticEngine()
    session = engine.begin("Task", "Claim")
    for _ in METHOD:
        session = engine.respond(session, "Response")
    with pytest.raises(StopIteration):
        engine.question(session)
    with pytest.raises(StopIteration):
        engine.respond(session, "Late response")
