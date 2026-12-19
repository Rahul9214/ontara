"""Deterministic guardrail routing for governed Ontara questions."""

import re

from ontara_app.config import METRICS, PERSONA_QUESTIONS

SUPPLIER_PATTERN = re.compile(r"\bSUP-[0-9]{3}\b(?!-\w)", re.IGNORECASE)
SUPPLIER_PREFIX = re.compile(r"\bsup(?:\b|[0-9_])", re.IGNORECASE)
IMPACT_PATTERN = re.compile(
    r"\b(?:impact(?:ed|s)?|blast|risks?|downstream|disruptions?|affected)\b",
    re.IGNORECASE,
)


def _words(text: str) -> str:
    """Compare whole phrases, allowing punctuation and whitespace variations."""
    return " " + " ".join(re.findall(r"\w+", text.casefold())) + " "


METRIC_PHRASES = {
    name: {_words(alias) for alias in contract["aliases"]} for name, contract in METRICS.items()
}


def classify_question(question: str) -> dict[str, str | None]:
    """Route one global metric or one supplier impact, never a partial answer."""
    normalized = _words(question)
    metrics = [
        name
        for name, phrases in METRIC_PHRASES.items()
        if any(phrase in normalized for phrase in phrases)
    ]
    unsupported = {"kind": "unsupported", "metric": None, "supplier_id": None}

    # Metric queries have no supplier filter. Never discard an explicit supplier ID.
    if SUPPLIER_PREFIX.search(question):
        suppliers = {match.upper() for match in SUPPLIER_PATTERN.findall(question)}
        remainder = SUPPLIER_PATTERN.sub(" ", question)
        if (
            metrics
            or len(suppliers) != 1
            or SUPPLIER_PREFIX.search(remainder)
            or not IMPACT_PATTERN.search(question)
        ):
            return unsupported
        return {"kind": "blast_radius", "metric": None, "supplier_id": suppliers.pop()}

    if len(metrics) == 1:
        return {"kind": "metric", "metric": metrics[0], "supplier_id": None}
    return unsupported


def verified_persona_questions(metric_name: str) -> list[tuple[str, str]]:
    """Validate every example through the same router as Ask Ontara."""
    questions = PERSONA_QUESTIONS[metric_name]
    if not questions:
        raise ValueError(f"No example questions for {metric_name}.")
    for persona, question in questions:
        route = classify_question(question)
        if route["kind"] != "metric" or route["metric"] != metric_name:
            raise ValueError(f"{persona} question did not resolve to {metric_name}.")
    roles = {persona for persona, _ in questions}
    if len(questions) != 3 or roles != {"Planning", "Procurement", "Logistics"}:
        raise ValueError(f"Incomplete persona coverage for {metric_name}.")
    return questions
