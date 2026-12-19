# Socratic Improvement Engine

A minimal, standalone Python implementation of a structured Socratic questioning method.

The engine's only job is to conduct the questioning sequence. A host supplies a task and an initial claim, presents each question to its model or agent, and returns the response. The engine advances through the method and retains the response sequence.

Prime-RL is an external system that may use this utility as an instructor. It is not imported, bundled, configured, or required here. The same applies to Sovereign and all other host systems.

## Method

1. Clarification
2. Definition
3. Assumptions
4. Evidence
5. Reasoning
6. Counterexample
7. Implications
8. Alternatives
9. Synthesis
10. Reflection

The sequence is a practical algorithmic operationalization of Socratic questioning, not a claim that Socrates used this exact ten-stage protocol.

## Minimal API

```python
from socratic_engine import SocraticEngine

engine = SocraticEngine()
session = engine.begin(
    task="Solve the task",
    claim="The proposed answer is correct because it worked once.",
)

while not session.complete:
    question = engine.question(session)
    response = ask_your_model(question.text)  # Host-owned inference
    session = engine.respond(session, response)

print(session.answers[-1])  # Response to the final reflection question
```

The engine does not perform inference, judge semantic correctness, calculate rewards, update model weights, manage rollouts, or persist data. Those responsibilities remain with the host.

## Install

```bash
python -m pip install .
```

Runtime dependencies: none. Python 3.11+. MIT license.
