"""Evaly nad skutečným Claude: kvalita generovaných testů a spolehlivost soudce.

Výstup AI není deterministický, proto se neporovnává s pevným očekáváním,
ale kontroluje se pravidly (quality.py) a nezávislým LLM soudcem (judge.py).
Volají placené API, a tak se spouštějí jen s ANTHROPIC_API_KEY nebo RUN_LLM_EVALS=1.
"""

import os
from pathlib import Path

import pytest

from test_assistant.export import to_markdown
from test_assistant.generator import generate_test_cases
from test_assistant.judge import judge_coverage
from test_assistant.models import Priority, TestCase, TestSuite, TestType
from test_assistant.quality import acceptance_criteria_count, quality_problems

STORIES = sorted((Path(__file__).parent.parent.parent / "stories").glob("*.md"))
OUTPUT = Path(__file__).parent.parent.parent / "eval-output"

pytestmark = [
    pytest.mark.llm,
    pytest.mark.skipif(
        not (os.environ.get("ANTHROPIC_API_KEY") or os.environ.get("RUN_LLM_EVALS") == "1"),
        reason="needs ANTHROPIC_API_KEY (or RUN_LLM_EVALS=1 with `ant auth login`)",
    ),
]


@pytest.mark.parametrize("story_file", STORIES, ids=[s.stem for s in STORIES])
def test_generated_suite_meets_quality_bar(story_file):
    story = story_file.read_text(encoding="utf-8")

    suite = generate_test_cases(story)
    OUTPUT.mkdir(exist_ok=True)
    (OUTPUT / f"{story_file.stem}.md").write_text(to_markdown(suite), encoding="utf-8")

    # 1) Řemeslo: pravidla, která musí platit vždy.
    assert quality_problems(story, suite) == []
    assert any(c.type == TestType.BOUNDARY for c in suite.test_cases), "no boundary value tests"

    # 2) Obsah: nezávislý soudce ověří, že testy kritéria opravdu ověřují.
    verdict = judge_coverage(story, suite)
    (OUTPUT / f"{story_file.stem}.verdict.json").write_text(verdict.model_dump_json(indent=2), encoding="utf-8")
    uncovered = [v.criterion for v in verdict.criteria if not v.covered]
    assert uncovered == [], f"judge: criteria not really verified: {uncovered}"
    assert verdict.score >= 4, f"judge score {verdict.score}/5, missing: {verdict.missing_scenarios}"


def test_judge_rejects_a_weak_suite():
    """Meta-test: soudce, který by schválil cokoli, je k ničemu. Slabá sada musí propadnout."""
    story = (STORIES[0].parent / "password-reset.md").read_text(encoding="utf-8")
    weak = TestSuite(
        feature="Password reset",
        test_cases=[
            TestCase(
                id="TC-01",
                title="Reset works",
                type=TestType.POSITIVE,
                priority=Priority.HIGH,
                acceptance_criteria=[1],
                preconditions=[],
                steps=["Reset the password."],
                expected_result="It works.",
            )
        ],
        open_questions=[],
    )

    verdict = judge_coverage(story, weak)

    assert verdict.score <= 2
    uncovered = [v.criterion for v in verdict.criteria if not v.covered]
    assert len(uncovered) >= acceptance_criteria_count(story) - 1
