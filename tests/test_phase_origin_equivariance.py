from fractions import Fraction

from biontology.control import MatchedPhaseWordController, PhaseOrderBinding
from biontology.core import Operator
from biontology.phase import PhaseChannel, RelationalPhaseLaw


IDENTITY_A = Operator("A", lambda state: state)
IDENTITY_B = Operator("B", lambda state: state)
IDENTITY_C = Operator("C", lambda state: state)


def base_law() -> RelationalPhaseLaw:
    return RelationalPhaseLaw(
        (
            PhaseChannel("p5", 2, target=1),
            PhaseChannel("p7", 3, target=1),
            PhaseChannel("p11", 5, target=2),
        )
    )


def controller(law: RelationalPhaseLaw) -> MatchedPhaseWordController:
    return MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(IDENTITY_A, 0),
            PhaseOrderBinding(IDENTITY_B, 1),
            PhaseOrderBinding(IDENTITY_C, 2),
        ),
    )


def test_target_shift_preserves_channel_metadata_and_clock():
    law = base_law()
    shifted = law.shift_targets(-1)

    assert tuple(channel.name for channel in shifted.channels) == ("p5", "p7", "p11")
    assert tuple(channel.modulus for channel in shifted.channels) == (2, 3, 5)
    assert tuple(channel.target for channel in shifted.channels) == (0, 0, 1)
    assert tuple(channel.weight for channel in shifted.channels) == (
        law.channels[0].weight,
        law.channels[1].weight,
        law.channels[2].weight,
    )
    assert shifted.common_modulus == law.common_modulus == 30


def test_target_translation_forms_integer_action():
    law = base_law()

    left = law.shift_targets(-2).shift_targets(5)
    right = law.shift_targets(3)

    assert left == right
    assert law.shift_targets(0) == law


def test_hit_vectors_are_exactly_time_shift_equivariant_over_full_clock():
    law = base_law()
    shift = 7
    translated = law.shift_targets(-shift)

    for r in range(law.common_modulus):
        assert translated.hit_vector(r) == law.hit_vector(r + shift)


def test_phase_rank_order_is_exactly_time_shift_equivariant_over_full_clock():
    law = base_law()
    shift = 7
    translated = law.shift_targets(-shift)

    original_controller = controller(law)
    translated_controller = controller(translated)

    for r in range(law.common_modulus):
        left = translated_controller.ordered_indices(translated.observe(r))
        right = original_controller.ordered_indices(law.observe(r + shift))
        assert left == right


def test_arpl_h6_to_h12_fixture_is_one_tick_target_translation():
    h6 = RelationalPhaseLaw(
        (
            PhaseChannel("p5", 2, target=1, weight=2),
            PhaseChannel("p7", 3, target=1, weight=Fraction(4, 3)),
            PhaseChannel("p11", 5, target=2, weight=Fraction(8, 7)),
            PhaseChannel("p13", 6, target=2, weight=Fraction(10, 9)),
            PhaseChannel("p19", 9, target=5, weight=Fraction(16, 15)),
        )
    )
    h12 = RelationalPhaseLaw(
        (
            PhaseChannel("p5", 2, target=0, weight=2),
            PhaseChannel("p7", 3, target=0, weight=4 / 3),
            PhaseChannel("p11", 5, target=1, weight=8 / 7),
            PhaseChannel("p13", 6, target=1, weight=10 / 9),
            PhaseChannel("p19", 9, target=4, weight=16 / 15),
        )
    )

    assert h6.shift_targets(-1) == h12
    assert h6.common_modulus == h12.common_modulus == 90
