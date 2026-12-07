"""LLM-as-judge: druhý, nezávislý pohled na kvalitu vygenerovaných testů."""

import anthropic

from test_assistant.claude import ask
from test_assistant.models import CoverageVerdict, TestSuite

SYSTEM = """You are a strict QA lead reviewing a test suite written by someone else.
For each acceptance criterion of the user story decide whether the test cases really verify it \
(a case that only mentions it without checking it does not count).
Score the whole suite from 1 to 5: 5 means you would accept it without changes, \
3 means usable but with clear gaps, 1 means it misses the point.
List important scenarios that are missing. Be critical, do not be polite."""


def judge_coverage(story: str, suite: TestSuite, client: anthropic.Anthropic | None = None) -> CoverageVerdict:
    client = client or anthropic.Anthropic()
    prompt = f"User story:\n\n{story}\n\nTest suite (JSON):\n\n{suite.model_dump_json(indent=2)}"
    return ask(client, SYSTEM, prompt, CoverageVerdict, effort="medium")
