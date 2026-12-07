"""Datový model testovacích případů. Claude vrací přesně tuhle strukturu (structured outputs)."""

from enum import Enum

from pydantic import BaseModel, Field


class TestType(str, Enum):
    __test__ = False  # pytest: není to testovací třída

    POSITIVE = "positive"
    NEGATIVE = "negative"
    BOUNDARY = "boundary"
    SECURITY = "security"
    USABILITY = "usability"


class Priority(str, Enum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class TestCase(BaseModel):
    __test__ = False  # není to pytest test, jen se tak jmenuje

    id: str = Field(description="Unique ID such as TC-01")
    title: str = Field(description="Short, specific name of the scenario")
    type: TestType
    priority: Priority
    acceptance_criteria: list[int] = Field(
        description="Numbers (1-based) of the acceptance criteria this case verifies; empty if none"
    )
    preconditions: list[str]
    steps: list[str] = Field(description="Concrete steps with concrete test data")
    expected_result: str


class TestSuite(BaseModel):
    __test__ = False

    feature: str = Field(description="Name of the feature under test")
    test_cases: list[TestCase]
    open_questions: list[str] = Field(
        description="Ambiguities in the user story that a tester should clarify with the team"
    )


class CriterionVerdict(BaseModel):
    criterion: int
    covered: bool
    reason: str


class CoverageVerdict(BaseModel):
    """Výsledek LLM-as-judge: pokrývají testy všechna akceptační kritéria?"""

    criteria: list[CriterionVerdict]
    score: int = Field(description="Overall quality of the test suite, 1 (poor) to 5 (excellent)")
    missing_scenarios: list[str]
