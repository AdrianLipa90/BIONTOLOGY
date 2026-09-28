from fractions import Fraction

from biontology.control import MatchedPhaseWordController, PhaseOrderBinding
from biontology.core import Operator, Relation, RelationalState
from biontology.phase import PhaseChannel, RelationalPhaseLaw
from biontology.word_graph import build_phase_word_graph, quotient_phase_word_graph_by_behavior


IDENTITY_A = Operator("A", lambda state: state)
IDENTITY_B = Operator("B", lambda state: state)
IDENTITY_C = Operator("C", lambda state: state)


def arpl_fixture_controller() -> MatchedPhaseWordController:
    law = RelationalPhaseLaw(
        (
            PhaseChannel("p5", 2, target=1),
            PhaseChannel("p7", 3, target=1),
            PhaseChannel("p11", 5, target=2),
        )
    )
    return MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(IDENTITY_A, 0),
            PhaseOrderBinding(IDENTITY_B, 1),
            PhaseOrderBinding(IDENTITY_C, 2),
        ),
    )


def test_arpl_fixture_word_graph_is_exact_over_common_clock():
    graph = build_phase_word_graph(arpl_fixture_controller())

    assert graph.common_modulus == 30
    assert graph.minimal_period == 30
    assert graph.compression_ratio == 1
    assert graph.distinct_word_count == 4
    assert graph.word_support_ratio == Fraction(2, 15)
    assert graph.node_collision_probability == Fraction(13, 50)
    assert graph.effective_word_count == Fraction(50, 13)

    counts = {node.permutation: node.count for node in graph.nodes}
    assert counts == {
        (0, 1, 2): 9,
        (0, 2, 1): 6,
        (1, 2, 0): 9,
        (2, 1, 0): 6,
    }

    masses = {node.permutation: node.mass for node in graph.nodes}
    assert masses == {
        (0, 1, 2): Fraction(3, 10),
        (0, 2, 1): Fraction(1, 5),
        (1, 2, 0): Fraction(3, 10),
        (2, 1, 0): Fraction(1, 5),
    }
    assert sum((node.mass for node in graph.nodes), Fraction()) == 1


def test_phase_word_graph_transition_mass_is_exact():
    graph = build_phase_word_graph(arpl_fixture_controller())

    assert sum(edge.count for edge in graph.edges) == 30
    assert sum((edge.mass for edge in graph.edges), Fraction()) == 1

    edge_counts = {
        (edge.source, edge.target): edge.count
        for edge in graph.edges
    }

    assert edge_counts[((1, 2, 0), (0, 1, 2))] == 5
    assert edge_counts[((0, 1, 2), (1, 2, 0))] == 5
    assert edge_counts[((0, 1, 2), (2, 1, 0))] == 4
    assert edge_counts[((2, 1, 0), (0, 2, 1))] == 2


def test_single_operator_word_graph_compresses_full_phase_clock():
    law = RelationalPhaseLaw((PhaseChannel("q", 5, target=3),))
    controller = MatchedPhaseWordController(
        law,
        (PhaseOrderBinding(IDENTITY_A, 0),),
    )

    graph = build_phase_word_graph(controller)

    assert graph.common_modulus == 5
    assert graph.minimal_period == 1
    assert graph.compression_ratio == Fraction(1, 5)
    assert graph.distinct_word_count == 1
    assert graph.nodes[0].permutation == (0,)
    assert graph.nodes[0].mass == 1
    assert graph.edges[0].source == (0,)
    assert graph.edges[0].target == (0,)
    assert graph.edges[0].mass == 1


def test_word_graph_is_deterministic_for_same_controller():
    controller = arpl_fixture_controller()

    first = build_phase_word_graph(controller)
    second = build_phase_word_graph(controller)

    assert first == second



def test_behavior_quotient_collapses_syntactically_distinct_identity_words():
    controller = arpl_fixture_controller()
    state = RelationalState(
        frozenset({"a", "b"}),
        frozenset({Relation("a", "b", "next")}),
    )

    quotient = quotient_phase_word_graph_by_behavior(controller, (state,))

    assert quotient.word_graph.distinct_word_count == 4
    assert quotient.class_count == 1
    assert quotient.behavioral_compression_ratio == Fraction(1, 4)
    assert quotient.class_collision_probability == 1
    assert quotient.effective_behavior_count == 1
    assert quotient.path_memory_witness is False
    assert quotient.behavioral_period == 1
    assert quotient.behavioral_clock_compression_ratio == Fraction(1, 30)
    assert all(quotient.behavior_class_at_tick(r) == 0 for r in range(30))
    assert quotient.classes[0].mass == 1
    assert sum(edge.mass for edge in quotient.edges) == 1


def test_behavior_quotient_preserves_noncommuting_path_memory():
    def add_x(state: RelationalState) -> RelationalState:
        nodes = set(state.nodes)
        nodes.add("x")
        relations = set(state.relations)
        relations.add(Relation("a", "x", "copy"))
        return RelationalState(frozenset(nodes), frozenset(relations), state.history)

    def bridge_x(state: RelationalState) -> RelationalState:
        if "x" not in state.nodes:
            return state
        relations = set(state.relations)
        relations.add(Relation("x", "b", "bridge"))
        return RelationalState(state.nodes, frozenset(relations), state.history)

    add = Operator("ADD", add_x)
    bridge = Operator("BRIDGE", bridge_x)
    law = RelationalPhaseLaw(
        (
            PhaseChannel("q2", 2, target=0),
            PhaseChannel("q3", 3, target=0),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(add, 0),
            PhaseOrderBinding(bridge, 1),
        ),
    )
    state = RelationalState(
        frozenset({"a", "b"}),
        frozenset({Relation("a", "b", "next")}),
    )

    quotient = quotient_phase_word_graph_by_behavior(controller, (state,))

    assert quotient.word_graph.common_modulus == 6
    assert quotient.word_graph.distinct_word_count == 2
    assert quotient.class_count == 2
    assert quotient.behavioral_compression_ratio == 1
    assert quotient.class_collision_probability == Fraction(1, 2)
    assert quotient.effective_behavior_count == 2
    assert quotient.path_memory_witness is True
    assert quotient.behavioral_period == 2
    assert quotient.behavioral_clock_compression_ratio == Fraction(1, 3)
    assert tuple(quotient.behavior_class_at_tick(r) for r in range(6)) == (0, 1, 0, 1, 0, 1)
    assert tuple(sorted(cls.mass for cls in quotient.classes)) == (
        Fraction(1, 2),
        Fraction(1, 2),
    )
    assert sum(edge.count for edge in quotient.edges) == 6
    assert sum((edge.mass for edge in quotient.edges), Fraction()) == 1


def test_behavior_quotient_requires_validation_domain():
    try:
        quotient_phase_word_graph_by_behavior(arpl_fixture_controller(), ())
    except ValueError as exc:
        assert "at least one validation state" in str(exc)
    else:
        raise AssertionError("empty behavior-validation domain must fail closed")


def test_phase_word_graph_is_covariant_under_common_time_origin_shift():
    controller = arpl_fixture_controller()
    shifted = MatchedPhaseWordController(
        controller.law.retarget_time_origin(1),
        controller.bindings,
    )

    original_graph = build_phase_word_graph(controller)
    shifted_graph = build_phase_word_graph(shifted)

    assert original_graph.time_shift_offset_to(shifted_graph) == 1
    assert original_graph.common_modulus == shifted_graph.common_modulus
    assert original_graph.minimal_period == shifted_graph.minimal_period
    assert original_graph.distinct_word_count == shifted_graph.distinct_word_count
    assert original_graph.node_collision_probability == shifted_graph.node_collision_probability
    assert original_graph.effective_word_count == shifted_graph.effective_word_count

    original_nodes = {
        (node.permutation, node.count, node.mass)
        for node in original_graph.nodes
    }
    shifted_nodes = {
        (node.permutation, node.count, node.mass)
        for node in shifted_graph.nodes
    }
    assert original_nodes == shifted_nodes

    original_edges = {
        (edge.source, edge.target, edge.count, edge.mass)
        for edge in original_graph.edges
    }
    shifted_edges = {
        (edge.source, edge.target, edge.count, edge.mass)
        for edge in shifted_graph.edges
    }
    assert original_edges == shifted_edges
