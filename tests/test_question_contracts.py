"""Exercise the same routes used by Ask Ontara and the contract verifier."""

import pytest

from ontara_app.config import METRICS, PERSONA_QUESTIONS
from ontara_app.routing import classify_question, verified_persona_questions


@pytest.mark.parametrize(
    ("metric", "persona", "question"),
    [
        (metric, persona, question)
        for metric, examples in PERSONA_QUESTIONS.items()
        for persona, question in examples
    ],
)
def test_persona_routes(metric, persona, question):
    assert classify_question(question) == {
        "kind": "metric",
        "metric": metric,
        "supplier_id": None,
    }, persona


@pytest.mark.parametrize(
    "question",
    [
        "How are we doing?",
        "Schedule a hotdesk",
        "A refill rate",
        "Compare fill rate and OTD",
        "What is the impact on OTD for SUP-003?",
        "Fill rate for SUP-003",
        "What is the impact of SUP-001 and SUP-003?",
        "What is the risk for SUP-0003?",
        "Downstream risk for SUP-003 and SUP-04",
        "OTD for SUP-01",
    ],
)
def test_no_partial_answers(question):
    assert classify_question(question) == {
        "kind": "unsupported",
        "metric": None,
        "supplier_id": None,
    }


@pytest.mark.parametrize(
    ("question", "expected"),
    [
        ("OTD (on-time delivery)", "On-Time Delivery"),
        ("  DOI? ", "Days of Inventory"),
        ("Order fill-rate", "Fill Rate"),
        ("What is our LANDED   unit Cost?", "Landed Cost / Unit"),
    ],
)
def test_punctuation_case_and_repeated_intent(question, expected):
    assert classify_question(question)["metric"] == expected


def test_repeated_supplier_is_one_impact_request():
    result = classify_question("Who is impacted by sup-003 (SUP-003)?")
    assert result == {"kind": "blast_radius", "metric": None, "supplier_id": "SUP-003"}


def test_every_contract_has_all_personas():
    assert METRICS.keys() == PERSONA_QUESTIONS.keys()
    for questions in PERSONA_QUESTIONS.values():
        assert {role for role, _ in questions} == {"Planning", "Procurement", "Logistics"}


def test_verifier_rejects_unroutable_or_incorrect_questions(monkeypatch):
    for question in ("How are we doing?", "What is our fill rate?"):
        monkeypatch.setitem(PERSONA_QUESTIONS, "On-Time Delivery", [("Planning", question)])
        with pytest.raises(ValueError, match="Planning question did not resolve"):
            verified_persona_questions("On-Time Delivery")


def test_verifier_rejects_empty_examples(monkeypatch):
    monkeypatch.setitem(PERSONA_QUESTIONS, "Fill Rate", [])
    with pytest.raises(ValueError, match="No example questions"):
        verified_persona_questions("Fill Rate")


def test_verifier_rejects_missing_persona(monkeypatch):
    monkeypatch.setitem(PERSONA_QUESTIONS, "Fill Rate", [("Planning", "Fill rate?")])
    with pytest.raises(ValueError, match="Incomplete persona coverage"):
        verified_persona_questions("Fill Rate")
