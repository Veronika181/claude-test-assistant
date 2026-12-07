"""Převod testovacích případů do formátů pro lidi a nástroje."""

from test_assistant.models import TestSuite, TestType


def to_markdown(suite: TestSuite) -> str:
    lines = [f"# Test cases: {suite.feature}", ""]
    lines += ["| ID | Title | Type | Priority | Criteria |", "|---|---|---|---|---|"]
    for c in suite.test_cases:
        criteria = ", ".join(str(n) for n in c.acceptance_criteria) or "-"
        lines.append(f"| {c.id} | {c.title} | {c.type.value} | {c.priority.value} | {criteria} |")
    for c in suite.test_cases:
        lines += ["", f"## {c.id}: {c.title}", ""]
        if c.preconditions:
            lines += ["**Preconditions:**", *[f"- {p}" for p in c.preconditions], ""]
        lines += ["**Steps:**", *[f"{i}. {s}" for i, s in enumerate(c.steps, 1)], ""]
        lines.append(f"**Expected result:** {c.expected_result}")
    if suite.open_questions:
        lines += ["", "## Open questions", "", *[f"- {q}" for q in suite.open_questions]]
    return "\n".join(lines) + "\n"


def to_gherkin(suite: TestSuite) -> str:
    lines = [f"Feature: {suite.feature}"]
    for c in suite.test_cases:
        lines += ["", f"  @{c.id} @{c.type.value} @{c.priority.value}", f"  Scenario: {c.title}"]
        keyword = "Given"
        for p in c.preconditions:
            lines.append(f"    {keyword} {p}")
            keyword = "And"
        keyword = "When"
        for s in c.steps:
            lines.append(f"    {keyword} {s}")
            keyword = "And"
        lines.append(f"    Then {c.expected_result}")
    return "\n".join(lines) + "\n"


def summary(suite: TestSuite) -> dict[str, int]:
    """Počty případů podle typu, např. pro report v CI."""
    return {t.value: sum(1 for c in suite.test_cases if c.type == t) for t in TestType}
