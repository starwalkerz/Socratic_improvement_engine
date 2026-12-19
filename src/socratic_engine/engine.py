"""Small state machine for conducting the Socratic method."""

from dataclasses import dataclass

from .method import METHOD


@dataclass(frozen=True, slots=True)
class Question:
    index: int
    stage: str
    text: str


@dataclass(frozen=True, slots=True)
class Session:
    task: str
    claim: str
    answers: tuple[str, ...] = ()

    @property
    def complete(self) -> bool:
        return len(self.answers) == len(METHOD)


class SocraticEngine:
    """Advance a host-provided model through the fixed Socratic sequence."""

    def begin(self, task: str, claim: str) -> Session:
        if not task.strip() or not claim.strip():
            raise ValueError("task and claim must be non-empty")
        return Session(task=task.strip(), claim=claim.strip())

    def question(self, session: Session) -> Question:
        if session.complete:
            raise StopIteration("Socratic session is complete")
        stage = METHOD[len(session.answers)]
        return Question(len(session.answers), stage.name, stage.question)

    def respond(self, session: Session, response: str) -> Session:
        if session.complete:
            raise StopIteration("Socratic session is complete")
        if not response.strip():
            raise ValueError("response must be non-empty")
        return Session(
            task=session.task,
            claim=session.claim,
            answers=session.answers + (response.strip(),),
        )
