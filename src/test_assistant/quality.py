"""Deterministická pravidla kvality: stejný výstup AI se tu vždy vyhodnotí stejně.

Pravidla neověřují, jestli jsou testy *chytré* (na to je judge.py), ale jestli
splňují základní řemeslo, které by po testerovi chtěl každý code review.
"""

import re

from test_assistant.models import TestSuite, TestType

CRITERION_LINE = re.compile(r"^\s*(\d+)[.)]\s+\S", re.MULTILINE)


def acceptance_criteria_count(story: str) -> int:
    """Počet číslovaných akceptačních kritérií ("1. ..." nebo "1) ...") v user story."""
    return len(CRITERION_LINE.findall(story))


def quality_problems(story: str, suite: TestSuite, min_cases: int = 5) -> list[str]:
    """Vrátí seznam porušených pravidel; prázdný seznam = sada je v pořádku."""
    problems: list[str] = []
    cases = suite.test_cases

    if len(cases) < min_cases:
        problems.append(f"Only {len(cases)} test cases, expected at least {min_cases}.")

    ids = [c.id for c in cases]
    duplicates = sorted({i for i in ids if ids.count(i) > 1})
    if duplicates:
        problems.append(f"Duplicate test case IDs: {', '.join(duplicates)}.")

    types = {c.type for c in cases}
    for required in (TestType.POSITIVE, TestType.NEGATIVE):
        if required not in types:
            problems.append(f"No {required.value} test case.")

    for case in cases:
        if not case.steps:
            problems.append(f"{case.id} has no steps.")
        if not case.expected_result.strip():
            problems.append(f"{case.id} has no expected result.")

    total = acceptance_criteria_count(story)
    if total:
        covered = {n for c in cases for n in c.acceptance_criteria}
        missing = [n for n in range(1, total + 1) if n not in covered]
        if missing:
            problems.append(f"Acceptance criteria without a test case: {missing}.")
        invalid = sorted(n for n in covered if n < 1 or n > total)
        if invalid:
            problems.append(f"Test cases refer to criteria that do not exist: {invalid}.")

    return problems
