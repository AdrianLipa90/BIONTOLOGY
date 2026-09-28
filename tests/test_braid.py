from itertools import permutations

from biontology.braid import (
    check_braid_relation,
    check_commutation_relation,
    check_inverse_pair,
    validate_braid_relations,
    validate_braid_representation,
    validate_phase_braid_word_graph,
)
from biontology.chromosome import Chromosome, Segment, decode_chromosome, encode_chromosome
from biontology.control import MatchedPhaseWordController, PhaseOrderBinding
from biontology.core import Operator
from biontology.phase import PhaseChannel, RelationalPhaseLaw


def chromosome_state(labels=("a", "b", "c", "d")):
    return encode_chromosome(Chromosome(tuple(Segment(label) for label in labels)))


def chromosome_permutation_domain(labels=("a", "b", "c", "d")):
    return tuple(
        chromosome_state(order)
        for order in permutations(labels)
    )


def adjacent_swap(name: str, left_index: int) -> Operator:
    def transform(state):
        chromosome = decode_chromosome(state)
        segments = list(chromosome.segments)
        right_index = left_index + 1
        segments[left_index], segments[right_index] = (
            segments[right_index],
            segments[left_index],
        )
        return encode_chromosome(
            Chromosome(tuple(segments)),
            history=state.history,
        )

    return Operator(name, transform)


def rotate_left(name: str) -> Operator:
    def transform(state):
        chromosome = decode_chromosome(state)
        segments = list(chromosome.segments)
        segments = segments[1:] + segments[:1]
        return encode_chromosome(
            Chromosome(tuple(segments)),
            history=state.history,
        )

    return Operator(name, transform)


SIGMA1 = adjacent_swap("sigma1", 0)
SIGMA2 = adjacent_swap("sigma2", 1)
SIGMA3 = adjacent_swap("sigma3", 2)
BAD = rotate_left("bad-rotate")


def test_adjacent_transpositions_satisfy_artin_braid_relation():
    state = chromosome_state()

    result = check_braid_relation(state, SIGMA1, SIGMA2)

    assert result.left_word == ("sigma1", "sigma2", "sigma1")
    assert result.right_word == ("sigma2", "sigma1", "sigma2")
    assert result.structurally_equal is True


def test_distant_transpositions_commute():
    state = chromosome_state()

    result = check_commutation_relation(state, SIGMA1, SIGMA3)

    assert result.structurally_equal is True


def test_declared_three_generator_system_passes_artin_relations_on_two_states():
    states = chromosome_permutation_domain()

    report = validate_braid_relations(
        states,
        (SIGMA1, SIGMA2, SIGMA3),
    )

    assert report.generator_names == ("sigma1", "sigma2", "sigma3")
    assert report.state_count == 2
    assert report.adjacent_braid_failures == ()
    assert report.distant_commutation_failures == ()
    assert report.passed is True


def test_bad_generator_is_rejected_by_relation_check():
    state = chromosome_state()

    result = check_braid_relation(state, SIGMA1, BAD)

    assert result.structurally_equal is False


def test_validation_report_records_braid_failure():
    report = validate_braid_relations(
        (chromosome_state(),),
        (SIGMA1, BAD),
    )

    assert report.passed is False
    assert report.adjacent_braid_failures == ((0, 0, 1),)


def test_empty_validation_domain_fails_closed():
    try:
        validate_braid_relations((), (SIGMA1, SIGMA2))
    except ValueError as exc:
        assert "at least one validation state" in str(exc)
    else:
        raise AssertionError("empty braid validation domain must fail closed")



def test_adjacent_swap_is_self_inverse_on_declared_state():
    result = check_inverse_pair(
        chromosome_state(),
        SIGMA1,
        SIGMA1,
    )

    assert result.passed is True
    assert result.forward_then_inverse_equal is True
    assert result.inverse_then_forward_equal is True


def test_finite_domain_braid_representation_gate_passes_for_adjacent_swaps():
    states = chromosome_permutation_domain()

    report = validate_braid_representation(
        states,
        (SIGMA1, SIGMA2, SIGMA3),
        (SIGMA1, SIGMA2, SIGMA3),
    )

    assert report.relation_report.passed is True
    assert report.inverse_failures == ()
    assert report.closure_failures == ()
    assert report.relation_report.state_count == 24
    assert report.passed is True


def test_wrong_inverse_fails_representation_gate():
    report = validate_braid_representation(
        chromosome_permutation_domain(),
        (SIGMA1,),
        (BAD,),
    )

    assert report.relation_report.passed is True
    assert report.inverse_failures == ((0, 0),)
    assert report.passed is False


def test_representation_gate_rejects_inverse_arity_mismatch():
    try:
        validate_braid_representation(
            (chromosome_state(),),
            (SIGMA1, SIGMA2),
            (SIGMA1,),
        )
    except ValueError as exc:
        assert "one supplied inverse" in str(exc)
    else:
        raise AssertionError("inverse arity mismatch must fail closed")



def test_phase_word_graph_passes_braid_gate_with_validated_generators():
    states = (
        chromosome_state(("a", "b", "c", "d")),
        chromosome_state(("w", "x", "y", "z")),
    )
    law = RelationalPhaseLaw(
        (
            PhaseChannel("p5", 2, target=1),
            PhaseChannel("p7", 3, target=1),
            PhaseChannel("p11", 5, target=2),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(SIGMA1, 0),
            PhaseOrderBinding(SIGMA2, 1),
            PhaseOrderBinding(SIGMA3, 2),
        ),
    )

    report = validate_phase_braid_word_graph(
        controller,
        states,
        (SIGMA1, SIGMA2, SIGMA3),
        (SIGMA1, SIGMA2, SIGMA3),
    )

    assert report.representation_report.passed is True
    assert report.generator_binding_failures == ()
    assert report.word_graph.common_modulus == 30
    assert report.word_graph.distinct_word_count == 4
    assert report.behavior_quotient.class_count == 4
    assert report.behavior_quotient.behavioral_compression_ratio == 1
    assert report.behavior_quotient.behavioral_period == 30
    assert report.behavior_quotient.behavioral_clock_compression_ratio == 1
    assert report.behavior_quotient.path_memory_witness is True
    assert report.passed is True


def test_phase_braid_gate_rejects_unvalidated_bound_operator():
    law = RelationalPhaseLaw(
        (
            PhaseChannel("a", 2, target=0),
            PhaseChannel("b", 3, target=0),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(SIGMA1, 0),
            PhaseOrderBinding(BAD, 1),
        ),
    )

    report = validate_phase_braid_word_graph(
        controller,
        chromosome_permutation_domain(),
        (SIGMA1,),
        (SIGMA1,),
    )

    assert report.representation_report.passed is True
    assert report.generator_binding_failures == (1,)
    assert report.passed is False



def test_phase_braid_gate_accepts_single_pass_state_iterable():
    states = (
        state
        for state in chromosome_permutation_domain()
    )
    law = RelationalPhaseLaw(
        (
            PhaseChannel("p5", 2, target=1),
            PhaseChannel("p7", 3, target=1),
            PhaseChannel("p11", 5, target=2),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(SIGMA1, 0),
            PhaseOrderBinding(SIGMA2, 1),
            PhaseOrderBinding(SIGMA3, 2),
        ),
    )

    report = validate_phase_braid_word_graph(
        controller,
        states,
        (SIGMA1, SIGMA2, SIGMA3),
        (SIGMA1, SIGMA2, SIGMA3),
    )

    assert report.passed is True
    assert report.representation_report.relation_report.state_count == 24
    assert report.behavior_quotient.validation_state_count == 24



def test_representation_gate_rejects_noninvariant_singleton_domain():
    report = validate_braid_representation(
        (chromosome_state(),),
        (SIGMA1,),
        (SIGMA1,),
    )

    assert report.relation_report.passed is True
    assert report.inverse_failures == ()
    assert report.closure_failures == (
        (0, 0, "generator"),
        (0, 0, "inverse"),
    )
    assert report.passed is False
