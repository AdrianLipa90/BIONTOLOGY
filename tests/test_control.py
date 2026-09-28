from biontology.control import (
    MatchedPhaseWordController,
    PhaseOrderBinding,
    compare_matched_orders,
    same_operator_multiset,
)
from biontology.core import Operator, Relation, RelationalState
from biontology.phase import PhaseChannel, RelationalPhaseLaw


def base_state() -> RelationalState:
    return RelationalState(
        frozenset({"a", "b"}),
        frozenset({Relation("a", "b", "next")}),
    )


def add_copy(state: RelationalState) -> RelationalState:
    nodes = set(state.nodes)
    nodes.add("a2")
    relations = set(state.relations)
    relations.add(Relation("a", "a2", "copy"))
    return RelationalState(frozenset(nodes), frozenset(relations), state.history)


def redirect_if_copy_exists(state: RelationalState) -> RelationalState:
    if "a2" not in state.nodes:
        return state
    relations = {
        relation
        for relation in state.relations
        if not (relation.source == "a" and relation.label == "next")
    }
    relations.add(Relation("a2", "b", "next"))
    return RelationalState(state.nodes, frozenset(relations), state.history)


def remove_copy_relation(state: RelationalState) -> RelationalState:
    relations = {
        relation
        for relation in state.relations
        if relation.label != "copy"
    }
    return RelationalState(state.nodes, frozenset(relations), state.history)


D = Operator("D", add_copy)
T = Operator("T", redirect_if_copy_exists)
C = Operator("C", remove_copy_relation)


def controller() -> MatchedPhaseWordController:
    law = RelationalPhaseLaw(
        (
            PhaseChannel("d-channel", 4, target=0),
            PhaseChannel("t-channel", 6, target=5),
            PhaseChannel("c-channel", 5, target=2),
        )
    )
    return MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(D, 0),
            PhaseOrderBinding(T, 1),
            PhaseOrderBinding(C, 2),
        ),
    )


def test_phase_controller_only_permutes_frozen_operator_multiset():
    ctrl = controller()
    observation = ctrl.law.observe(5)

    original = tuple(binding.operator for binding in ctrl.bindings)
    ordered = ctrl.ordered_word(observation)

    assert same_operator_multiset(original, ordered)
    assert len(original) == len(ordered)


def test_phase_controller_orders_by_exact_circular_target_distance():
    ctrl = controller()
    observation = ctrl.law.observe(5)

    # At displacement 5:
    # T is exactly on target (5 mod 6);
    # C has distance 2/5 from target 2 mod 5;
    # D has distance 1/4 from target 0 mod 4.
    # Therefore T, D, C is the exact stable order.
    assert tuple(op.name for op in ctrl.ordered_word(observation)) == ("T", "D", "C")

    ranks = ctrl.apply(base_state(), observation).ranks
    assert tuple(rank.operator_name for rank in ranks) == ("T", "D", "C")
    assert tuple(rank.circular_distance for rank in ranks) == (
        0,
        __import__("fractions").Fraction(1, 4),
        __import__("fractions").Fraction(2, 5),
    )


def test_phase_order_can_change_with_observation_without_changing_multiset():
    ctrl = controller()

    word_at_5 = ctrl.ordered_word(ctrl.law.observe(5))
    word_at_2 = ctrl.ordered_word(ctrl.law.observe(2))

    assert same_operator_multiset(word_at_5, word_at_2)
    assert tuple(op.name for op in word_at_5) != tuple(op.name for op in word_at_2)


def test_phase_control_preserves_operator_history_order():
    ctrl = controller()
    observation = ctrl.law.observe(5)
    result = ctrl.apply(base_state(), observation)

    assert result.ordered_operator_names == ("T", "D", "C")
    assert result.state.history == ("T", "D", "C")


def test_duplicate_operator_occurrences_are_preserved():
    law = RelationalPhaseLaw(
        (
            PhaseChannel("a", 3, target=0),
            PhaseChannel("b", 4, target=1),
        )
    )
    ctrl = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(D, 0),
            PhaseOrderBinding(D, 1),
            PhaseOrderBinding(T, 0),
        ),
    )
    observation = law.observe(1)

    original = tuple(binding.operator for binding in ctrl.bindings)
    ordered = ctrl.ordered_word(observation)

    assert same_operator_multiset(original, ordered)
    assert sum(operator is D for operator in ordered) == 2
    assert sum(operator is T for operator in ordered) == 1


def test_out_of_range_binding_is_rejected():
    law = RelationalPhaseLaw((PhaseChannel("a", 3),))
    try:
        MatchedPhaseWordController(
            law,
            (PhaseOrderBinding(D, 1),),
        )
    except ValueError as exc:
        assert "outside the phase law" in str(exc)
    else:
        raise AssertionError("out-of-range binding must fail")



def test_matched_order_comparison_isolates_order_only():
    ctrl = controller()
    observation = ctrl.law.observe(5)
    phase_word = ctrl.ordered_word(observation)
    control_word = (D, T, C)

    comparison = compare_matched_orders(base_state(), phase_word, control_word)

    assert comparison.phase_order_names == ("T", "D", "C")
    assert comparison.control_order_names == ("D", "T", "C")
    assert comparison.phase_state.history == ("T", "D", "C")
    assert comparison.control_state.history == ("D", "T", "C")
    assert comparison.structurally_equal is False


def test_matched_order_comparison_rejects_unmatched_multiset():
    try:
        compare_matched_orders(base_state(), (D, T), (D, C))
    except ValueError as exc:
        assert "same operator multiset" in str(exc)
    else:
        raise AssertionError("unmatched control must fail closed")
