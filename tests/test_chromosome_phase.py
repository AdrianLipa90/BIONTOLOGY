from biontology.chromosome import Chromosome, Segment
from biontology.chromosome_phase import (
    ChromosomePhaseBinding,
    build_chromosome_phase_controller,
    compare_chromosome_phase_to_control,
    run_chromosome_phase,
)
from biontology.phase import PhaseChannel, RelationalPhaseLaw


def fixture():
    source = Chromosome(tuple(Segment(x) for x in ("a", "b", "c", "d")))
    donor = Chromosome(tuple(Segment(x) for x in ("u", "v", "w", "x")))

    D = lambda c: c.duplicate(0, tag="d0")
    I = lambda c: c.invert(0, 2)
    T = lambda c: c.translocate(len(c.segments) - 1, 0)
    R = lambda c: c.recombine(donor, left_cut=2, right_cut=1, tag="r0")

    law = RelationalPhaseLaw(
        (
            PhaseChannel("D", 4, target=0),
            PhaseChannel("I", 3, target=1),
            PhaseChannel("T", 5, target=2),
            PhaseChannel("R", 7, target=3),
        )
    )

    controller = build_chromosome_phase_controller(
        law,
        (
            ChromosomePhaseBinding("D", D, 0),
            ChromosomePhaseBinding("I", I, 1),
            ChromosomePhaseBinding("T", T, 2),
            ChromosomePhaseBinding("R", R, 3),
        ),
    )
    return source, controller


def test_phase_orders_real_chromosome_DITR_operators():
    source, controller = fixture()
    observation = controller.law.observe(3)

    run = run_chromosome_phase(source, controller, observation)

    assert run.ordered_operator_names == ("R", "T", "D", "I")
    assert len(run.chromosome.segments) > 0


def test_chromosome_phase_vs_identity_control_is_matched_and_structurally_distinct():
    source, controller = fixture()
    observation = controller.law.observe(3)

    comparison = compare_chromosome_phase_to_control(
        source,
        controller,
        observation,
        control_permutation=(0, 1, 2, 3),
    )

    assert comparison.operator_comparison.phase_order_names == ("R", "T", "D", "I")
    assert comparison.operator_comparison.control_order_names == ("D", "I", "T", "R")
    assert comparison.operator_comparison.structurally_equal is False
    assert comparison.phase_chromosome != comparison.control_chromosome


def test_invalid_control_permutation_fails_closed():
    source, controller = fixture()
    observation = controller.law.observe(3)

    try:
        compare_chromosome_phase_to_control(
            source,
            controller,
            observation,
            control_permutation=(0, 1, 2, 2),
        )
    except ValueError as exc:
        assert "every binding index exactly once" in str(exc)
    else:
        raise AssertionError("invalid matched control permutation must fail")
