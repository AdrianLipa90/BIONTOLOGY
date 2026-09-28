import json
from pathlib import Path

from biontology.control import (
    MatchedPhaseWordController,
    PhaseOrderBinding,
    compare_matched_orders,
)
from biontology.core import Operator, Relation, RelationalState
from biontology.integrations.arpl import ARPLPhaseBridge


FIXTURE = Path(__file__).parent / "fixtures" / "arpl_h6_p5_p7_p11_v1.json"


def base_state() -> RelationalState:
    return RelationalState(
        frozenset({"a", "b"}),
        frozenset({Relation("a", "b", "next")}),
    )


def add_x(state: RelationalState) -> RelationalState:
    nodes = set(state.nodes)
    nodes.add("x")
    relations = set(state.relations)
    relations.add(Relation("a", "x", "copy"))
    return RelationalState(frozenset(nodes), frozenset(relations), state.history)


def bridge_x_if_present(state: RelationalState) -> RelationalState:
    if "x" not in state.nodes:
        return state
    relations = set(state.relations)
    relations.add(Relation("x", "b", "bridge"))
    return RelationalState(state.nodes, frozenset(relations), state.history)


def remove_x_if_present(state: RelationalState) -> RelationalState:
    if "x" not in state.nodes:
        return state
    nodes = set(state.nodes)
    nodes.remove("x")
    relations = {
        relation
        for relation in state.relations
        if relation.source != "x" and relation.target != "x"
    }
    return RelationalState(frozenset(nodes), frozenset(relations), state.history)


P5 = Operator("P5", add_x)
P7 = Operator("P7", bridge_x_if_present)
P11 = Operator("P11", remove_x_if_present)


def fixture_bridge() -> ARPLPhaseBridge:
    payload = json.loads(FIXTURE.read_text(encoding="utf-8"))
    return ARPLPhaseBridge.from_exported_records(
        payload["h"],
        payload["records"],
        source_ref=payload["source_ref"],
    )


def test_canonical_arpl_fixture_drives_matched_operator_order_end_to_end():
    bridge = fixture_bridge()
    controller = MatchedPhaseWordController(
        bridge.law,
        (
            PhaseOrderBinding(P5, 0),
            PhaseOrderBinding(P7, 1),
            PhaseOrderBinding(P11, 2),
        ),
    )

    observation = bridge.observe_dyadic_time(2)
    phase_word = controller.ordered_word(observation)
    control_word = controller.word_from_permutation((0, 1, 2))

    assert observation.hits == (False, False, True)
    assert tuple(operator.name for operator in phase_word) == ("P11", "P7", "P5")
    assert tuple(operator.name for operator in control_word) == ("P5", "P7", "P11")

    comparison = compare_matched_orders(
        base_state(),
        phase_word,
        control_word,
    )

    assert comparison.structurally_equal is False
    assert comparison.phase_state.history == ("P11", "P7", "P5")
    assert comparison.control_state.history == ("P5", "P7", "P11")

    # Phase-selected order removes x before it exists, then adds it last.
    assert "x" in comparison.phase_state.nodes
    assert Relation("a", "x", "copy") in comparison.phase_state.relations

    # Identity-order control creates/uses x and then removes it.
    assert "x" not in comparison.control_state.nodes
    assert all(
        relation.source != "x" and relation.target != "x"
        for relation in comparison.control_state.relations
    )
