# Claude Test Assistant

[![Tests](https://github.com/Veronika181/claude-test-assistant/actions/workflows/tests.yml/badge.svg)](https://github.com/Veronika181/claude-test-assistant/actions/workflows/tests.yml)

![pytest run: 14 passed, LLM evals skipped locally without an API key (they run in CI)](docs/images/test-run.png)

**AI in testing, from both sides:**

1. **AI helps the tester.** Give it a user story with acceptance criteria and [Claude](https://www.anthropic.com/claude) designs test cases: positive, negative, boundary-value and security cases, each linked to the criteria it verifies, plus open questions for the team. Output as Markdown, Gherkin (`.feature`) or JSON.
2. **The tester tests the AI.** AI output is not deterministic, so you cannot assert on an exact answer. The project shows how to test it anyway: with structured output, rule-based quality checks, an independent LLM judge, a meta-test of the judge, and recorded fixtures for fast, free unit tests.

Written in **Python** with the official [Anthropic SDK](https://github.com/anthropics/anthropic-sdk-python), **Pydantic** and **pytest**.

## Example

Input: [`stories/vignette-purchase.md`](stories/vignette-purchase.md) (buying a motorway vignette, 6 acceptance criteria, in Czech; the assistant answers in the language of the story).

Output (example in the format the assistant produces): [Markdown](examples/vignette-purchase.md) · [Gherkin](examples/vignette-purchase.feature)

```gherkin
  @TC-04 @boundary @medium
  Scenario: SPZ s 1 znakem je odmítnuta
    Given Zákazník je na stránce nákupu dálniční známky.
    When Zadej SPZ A do obou polí.
    And Pokračuj.
    Then Zobrazí se chyba o neplatné délce SPZ a zákazník nemůže pokračovat.
```

## How the AI output is tested

| Layer | What it checks | Runs |
|---|---|---|
| **Structured output** | Claude must answer in the exact `TestSuite` schema (Pydantic). No parsing of free text, no broken JSON. | every call |
| **Unit tests** (`tests/unit`) | Request parameters, refusal and truncation handling, quality rules and exports - against a fake client and a recorded response. Fast, free, deterministic. | every push and PR |
| **Quality rules** (`quality.py`) | Craft every reviewer would ask for: enough cases, unique IDs, positive *and* negative cases, steps and expected results present, **every acceptance criterion covered**, no references to criteria that do not exist. | unit tests + evals |
| **LLM-as-judge** (`judge.py`) | A second, independent call reviews whether the cases *really* verify each criterion and scores the suite 1-5. Evals require all criteria covered and a score of at least 4. | evals |
| **Judge meta-test** | A judge that approves everything is useless: a deliberately weak suite must score 2 or less. | evals |

Evals call the paid API, so in CI they run only on demand and weekly (to notice when a model update changes the quality), and only if the `ANTHROPIC_API_KEY` secret is set. Generated test cases and judge verdicts are attached to the run summary and uploaded as artifacts.

## Usage

```
pip install -e ".[test]"
ant auth login          # or set ANTHROPIC_API_KEY

python -m test_assistant stories/password-reset.md                     # Markdown to stdout
python -m test_assistant stories/money-transfer.md --format gherkin --out transfer.feature
```

Rule violations are printed as warnings, so a weak answer never passes unnoticed.

```
pytest -m "not llm"     # unit tests, no API key needed
pytest -m llm           # evals against the real model (costs a few cents)
```

The model is `claude-opus-5-5` by default; set `CLAUDE_MODEL` to compare another one on the same evals.

## Project structure

```
src/test_assistant/
  models.py      # TestCase, TestSuite, CoverageVerdict (Pydantic = the output contract)
  claude.py      # one place for API calls: structured output, refusal + truncation handling, fallback
  generator.py   # user story -> TestSuite (system prompt with test design rules)
  judge.py       # LLM-as-judge: are the criteria really verified?
  quality.py     # deterministic quality rules
  export.py      # Markdown, Gherkin, summary
stories/         # sample user stories (vignette purchase, password reset, money transfer)
tests/unit/      # no API
tests/evals/     # real API, marked @pytest.mark.llm
```

## Author

Veronika Ondrušová · QA Engineer · [LinkedIn](https://www.linkedin.com/in/veronika-ondrusova/) · [Portfolio](https://veronika181.github.io/)
