"""Společné volání Claude se strukturovaným výstupem."""

import os
from typing import TypeVar

import anthropic
from pydantic import BaseModel

MODEL = os.environ.get("CLAUDE_MODEL", "claude-opus-5-5")
T = TypeVar("T", bound=BaseModel)


class ClaudeRefusalError(RuntimeError):
    """Claude odmítl požadavek (stop_reason == "refusal")."""


def ask(client: anthropic.Anthropic, system: str, prompt: str, output: type[T], effort: str = "high") -> T:
    """Pošle dotaz a vrátí odpověď zvalidovanou podle Pydantic modelu `output`."""
    response = client.beta.messages.parse(
        model=MODEL,
        max_tokens=16000,
        system=system,
        messages=[{"role": "user", "content": prompt}],
        output_format=output,
        output_config={"effort": effort},
        # Když bezpečnostní filtr požadavek odmítne, API ho samo zkusí na záložním modelu.
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
    )
    if response.stop_reason == "refusal":
        details = response.stop_details
        raise ClaudeRefusalError(details.explanation if details else "Claude refused the request")
    if response.stop_reason == "max_tokens":
        raise RuntimeError("Odpověď byla useknutá (max_tokens), zkraťte user story nebo zvyšte limit.")
    if response.parsed_output is None:
        raise RuntimeError("Claude nevrátil platnou strukturovanou odpověď.")
    return response.parsed_output
