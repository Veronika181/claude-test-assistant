"""Generátor s podvrženým klientem: ověřuje, co se posílá do API a jak se zpracuje odpověď."""

from types import SimpleNamespace

import pytest

from test_assistant.claude import ClaudeRefusalError
from test_assistant.generator import generate_test_cases
from test_assistant.judge import judge_coverage
from test_assistant.models import CoverageVerdict, TestSuite


class FakeClient:
    """Napodobí client.beta.messages.parse(...) a zapamatuje si poslané parametry."""

    def __init__(self, parsed_output=None, stop_reason="end_turn", stop_details=None):
        self.calls = []
        self._response = SimpleNamespace(
            parsed_output=parsed_output, stop_reason=stop_reason, stop_details=stop_details
        )
        self.beta = SimpleNamespace(messages=SimpleNamespace(parse=self._parse))

    def _parse(self, **kwargs):
        self.calls.append(kwargs)
        return self._response


def test_sends_story_with_structured_output_and_fallback(vignette_story, recorded_suite):
    client = FakeClient(parsed_output=recorded_suite)

    suite = generate_test_cases(vignette_story, client=client)

    assert suite == recorded_suite
    request = client.calls[0]
    assert request["model"] == "claude-opus-5-5"
    assert request["output_format"] is TestSuite
    assert request["fallbacks"] == "default"
    assert "server-side-fallback-2026-07-01" in request["betas"]
    assert vignette_story in request["messages"][0]["content"]
    assert "boundary values" in request["system"]


def test_refusal_raises_clear_error(vignette_story):
    client = FakeClient(stop_reason="refusal", stop_details=SimpleNamespace(explanation="declined"))

    with pytest.raises(ClaudeRefusalError, match="declined"):
        generate_test_cases(vignette_story, client=client)


def test_truncated_answer_is_not_silently_accepted(vignette_story):
    client = FakeClient(stop_reason="max_tokens")

    with pytest.raises(RuntimeError, match="max_tokens"):
        generate_test_cases(vignette_story, client=client)


def test_judge_receives_story_and_suite(vignette_story, recorded_suite):
    verdict = CoverageVerdict(criteria=[], score=5, missing_scenarios=[])
    client = FakeClient(parsed_output=verdict)

    assert judge_coverage(vignette_story, recorded_suite, client=client) == verdict
    request = client.calls[0]
    assert request["output_format"] is CoverageVerdict
    assert "TC-09" in request["messages"][0]["content"]
