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


@pytest.mark.parametrize(
    ("global_question", "unsupported"),
    [
        ("OTD", "OTD for PLT-001"),
        ("Fill rate", "Fill rate for September 2026"),
        ("Order fill-rate", "Fill rate by order ORD-2"),
        ("Current OTD?", "OTD at plant 12"),
        ("Show overall DOI", "DOI by part PRT_004"),
        ("Inventory coverage", "Inventory coverage per customer"),
        ("Customer deliveries arrived on time", "Customer OTD"),
        ("Delivery performance", "Delivery performance on SHP-007"),
        ("On time shipment delivery", "OTD for shipment SHP-XYZ"),
        ("OTD / OTD", "OTD between 2026-01-01 and 2026-02-01"),
        ("What is our fill rate?", "Update the fill rate"),
        ("Landed cost per unit", "Landed cost and total sales"),
        ("Days of supply", "Days of supply last week"),
        ("Show DOI please", "Show DOI and delete orders"),
        ("OTD and on-time delivery", "OTD and supplier risk"),
    ],
)
def test_global_metric_only(global_question, unsupported):
    assert classify_question(global_question)["kind"] == "metric"
    assert classify_question(unsupported)["kind"] == "unsupported"


@pytest.mark.parametrize(
    "question",
    [
        "Who is affected by SUP-003?",
        "What is the downstream impact of disrupted supplier SUP-003?",
        "Blast radius for SUP-003",
        "SUP-003 disruption risk",
    ],
)
def test_supplier_impact_only(question):
    assert classify_question(question)["kind"] == "blast_radius"
    for extra in (" at PLT-002", " in June", " and cancel shipment"):
        assert classify_question(question + extra)["kind"] == "unsupported"


@pytest.mark.parametrize(
    ("question", "metric", "invalid"),
    [
        ("Outbound OTD", "On-Time Delivery", "Outbound fill rate"),
        ("Inventory coverage", "Days of Inventory", "Outbound inventory coverage"),
        ("Landed cost per unit", "Landed Cost / Unit", "Outbound landed cost per unit"),
        ("What percentage of OTD?", "On-Time Delivery", "OTD per unit"),
        ("What percentage of fill rate?", "Fill Rate", "What percentage of landed cost"),
        ("How many days of supply?", "Days of Inventory", "How many OTD?"),
        ("Order fill rate", "Fill Rate", "Inventory coverage rate"),
        ("Average landed cost", "Landed Cost / Unit", "Average fill rate"),
    ],
)
def test_metric_modifiers(question, metric, invalid):
    assert classify_question(question) == {"kind": "metric", "metric": metric, "supplier_id": None}
    assert classify_question(invalid) == {
        "kind": "unsupported", "metric": None, "supplier_id": None,
    }


@pytest.mark.parametrize(
    "grouped",
    ["Impact of SUP-003 by parts", "Risk of SUP-003 by customers", "Impact by orders for SUP-003"],
)
def test_supplier_grouping(grouped):
    assert classify_question("Who is affected by SUP-003?") == {
        "kind": "blast_radius",
        "metric": None,
        "supplier_id": "SUP-003",
    }
    assert classify_question(grouped) == {
        "kind": "unsupported", "metric": None, "supplier_id": None,
    }
