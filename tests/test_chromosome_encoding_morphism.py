from itertools import permutations

from biontology.chromosome import (
    Chromosome,
    Segment,
    decode_chromosome,
    encode_chromosome,
    lift_chromosome_operator,
)
from biontology.core import structural_signature
from biontology.morphism import validate_finite_operator_morphism


LABELS = ("a", "b", "c", "d")


def chromosome_domain():
    return tuple(
        Chromosome(tuple(Segment(label) for label in order))
        for order in permutations(LABELS)
    )


def adjacent_swap_chromosome(left_index: int):
    def transform(chromosome: Chromosome) -> Chromosome:
        segments = list(chromosome.segments)
        right_index = left_index + 1
        segments[left_index], segments[right_index] = (
            segments[right_index],
            segments[left_index],
        )
        return Chromosome(tuple(segments))

    return transform


S1 = adjacent_swap_chromosome(0)
S2 = adjacent_swap_chromosome(1)
S3 = adjacent_swap_chromosome(2)

RS1 = lift_chromosome_operator("sigma1", S1)
RS2 = lift_chromosome_operator("sigma2", S2)
RS3 = lift_chromosome_operator("sigma3", S3)


def test_chromosome_encoding_is_operator_isomorphism_on_full_permutation_domain():
    source_states = chromosome_domain()
    target_states = tuple(encode_chromosome(state) for state in source_states)

    report = validate_finite_operator_morphism(
        source_states,
        target_states,
        {
            "sigma1": S1,
            "sigma2": S2,
            "sigma3": S3,
        },
        {
            "sigma1": RS1,
            "sigma2": RS2,
            "sigma3": RS3,
        },
        encode_chromosome,
        source_key=lambda chromosome: chromosome.segments,
        target_key=structural_signature,
        inverse=decode_chromosome,
    )

    assert report.failures == ()
    assert report.source_size == 24
    assert report.target_size == 24
    assert report.injective
    assert report.surjective
    assert report.inverse_roundtrip is True
    assert report.isomorphism_passed


def test_wrong_lift_is_detected_by_commuting_diagram_gate():
    source_states = chromosome_domain()
    target_states = tuple(encode_chromosome(state) for state in source_states)

    report = validate_finite_operator_morphism(
        source_states,
        target_states,
        {"sigma1": S1},
        {"sigma1": RS2},
        encode_chromosome,
        source_key=lambda chromosome: chromosome.segments,
        target_key=structural_signature,
        inverse=decode_chromosome,
    )

    assert report.injective
    assert report.surjective
    assert report.inverse_roundtrip is True
    assert report.homomorphism_passed is False
    assert report.isomorphism_passed is False
    assert any(failure.kind == "commuting" for failure in report.failures)
