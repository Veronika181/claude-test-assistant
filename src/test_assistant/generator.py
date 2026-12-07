"""Generování testovacích případů z user story."""

import anthropic

from test_assistant.claude import ask
from test_assistant.models import TestSuite

SYSTEM = """You are a senior QA engineer. You design test cases from user stories.

Rules:
- Cover every acceptance criterion with at least one test case and list its number in acceptance_criteria.
- Go beyond the happy path: include negative cases, boundary values (just below, at and just above each limit) \
and, where relevant, security cases (e.g. injection, authorization).
- Steps must be concrete and use concrete test data, so anyone can run them without guessing.
- One test case checks one thing. Expected results must be observable and verifiable.
- IDs are TC-01, TC-02, ... in order.
- Do not invent requirements. If the story is ambiguous, write a question into open_questions instead.
- Write in the same language as the user story."""


def generate_test_cases(story: str, client: anthropic.Anthropic | None = None) -> TestSuite:
    client = client or anthropic.Anthropic()
    return ask(client, SYSTEM, f"Design test cases for this user story:\n\n{story}", TestSuite)
