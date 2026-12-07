from test_assistant.export import summary, to_gherkin, to_markdown


def test_markdown_has_overview_table_and_every_case(recorded_suite):
    md = to_markdown(recorded_suite)

    assert md.startswith("# Test cases: Nákup elektronické dálniční známky")
    assert "| ID | Title | Type | Priority | Criteria |" in md
    for case in recorded_suite.test_cases:
        assert f"## {case.id}: {case.title}" in md
    assert "## Open questions" in md


def test_gherkin_scenarios_have_given_when_then_and_tags(recorded_suite):
    gherkin = to_gherkin(recorded_suite)
    scenarios = gherkin.split("  Scenario: ")[1:]

    assert gherkin.startswith("Feature: ")
    assert len(scenarios) == len(recorded_suite.test_cases)
    for scenario in scenarios:
        assert "    Given " in scenario
        assert "    When " in scenario
        assert "    Then " in scenario
    assert "@TC-09 @negative @high" in gherkin


def test_summary_counts_cases_by_type(recorded_suite):
    counts = summary(recorded_suite)

    assert sum(counts.values()) == len(recorded_suite.test_cases)
    assert counts["boundary"] == 6
    assert counts["security"] == 1
