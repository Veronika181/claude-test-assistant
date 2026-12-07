from pathlib import Path

import pytest

from test_assistant.models import TestSuite

ROOT = Path(__file__).parent.parent
STORIES = ROOT / "stories"
FIXTURES = Path(__file__).parent / "fixtures"


@pytest.fixture
def vignette_story() -> str:
    return (STORIES / "vignette-purchase.md").read_text(encoding="utf-8")


@pytest.fixture
def recorded_suite() -> TestSuite:
    """Uložená ukázková odpověď ve formátu, který vrací Claude.

    Unit testy díky ní neplatí za API a jsou deterministické. Novou lze uložit příkazem
    python -m test_assistant stories/vignette-purchase.md --format json --out tests/fixtures/vignette-suite.json
    """
    return TestSuite.model_validate_json((FIXTURES / "vignette-suite.json").read_text(encoding="utf-8"))
