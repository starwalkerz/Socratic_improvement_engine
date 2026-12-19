"""Standalone Socratic method utility."""

from .engine import Question, Session, SocraticEngine
from .method import METHOD, Stage

__all__ = ["METHOD", "Question", "Session", "SocraticEngine", "Stage"]
