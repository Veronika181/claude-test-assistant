"""Deterministická pravidla kvality nad uloženou odpovědí a nad záměrně vadnými sadami."""

from test_assistant.models import TestType
from test_assistant.quality import acceptance_criteria_count, quality_problems


def test_counts_numbered_acceptance_criteria(vignette_story):
    assert acceptance_criteria_count(vignette_story) == 6


def test_recorded_suite_passes_all_rules(vignette_story, recorded_suite):
    assert quality_problems(vignette_story, recorded_suite) == []


def test_reports_uncovered_acceptance_criteria(vignette_story, recorded_suite):
    suite = recorded_suite.model_copy(deep=True)
    suite.test_cases = [c for c in suite.test_cases if 4 not in c.acceptance_criteria]

    assert "Acceptance criteria without a test case: [4]." in quality_problems(vignette_story, suite)


def test_reports_missing_negative_cases(vignette_story, recorded_suite):
    suite = recorded_suite.model_copy(deep=True)
    suite.test_cases = [c for c in suite.test_cases if c.type != TestType.NEGATIVE]

    assert "No negative test case." in quality_problems(vignette_story, suite)


def test_reports_duplicate_ids_and_too_few_cases(vignette_story, recorded_suite):
    suite = recorded_suite.model_copy(deep=True)
    suite.test_cases = [suite.test_cases[0], suite.test_cases[0]]

    problems = quality_problems(vignette_story, suite)
    assert "Duplicate test case IDs: TC-01." in problems
    assert "Only 2 test cases, expected at least 5." in problems


def test_reports_references_to_criteria_that_do_not_exist(vignette_story, recorded_suite):
    suite = recorded_suite.model_copy(deep=True)
    suite.test_cases[0].acceptance_criteria = [1, 9]

    assert "Test cases refer to criteria that do not exist: [9]." in quality_problems(vignette_story, suite)


def test_reports_case_without_steps(vignette_story, recorded_suite):
    suite = recorded_suite.model_copy(deep=True)
    suite.test_cases[2].steps = []

    assert "TC-03 has no steps." in quality_problems(vignette_story, suite)
