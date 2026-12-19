"""The fixed, inspectable Socratic questioning algorithm."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Stage:
    name: str
    question: str


METHOD = (
    Stage("clarification", "What exactly is the claim or proposed solution? State it precisely."),
    Stage("definition", "Which key terms need definition, and what do those definitions exclude?"),
    Stage("assumptions", "What must be true for the claim to hold? Which assumption is least secure?"),
    Stage("evidence", "What evidence supports the claim, and what evidence could count against it?"),
    Stage("reasoning", "How does the evidence support the conclusion? Make each inferential step explicit."),
    Stage("counterexample", "What counterexample or failure case would challenge the claim?"),
    Stage("implications", "If the claim is true, what else follows? Are those consequences consistent?"),
    Stage("alternatives", "What is the strongest plausible alternative explanation or solution?"),
    Stage("synthesis", "In light of the questions, what is the strongest revised claim or solution?"),
    Stage("reflection", "What remains uncertain, how confident should you be, and what should be tested next?"),
)
