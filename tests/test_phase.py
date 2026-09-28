from fractions import Fraction
from math import isclose

from biontology.phase import (
    Congruence,
    ModularPhase,
    PhaseChannel,
    PhaseRefinementTower,
    RelationalPhaseLaw,
    joint_hit_density,
    merge_congruences,
    merge_many_congruences,
    trace_finite_orbit,
)


def test_modular_phase_is_canonical_and_exact():
    phase = ModularPhase(14, 6)
    assert phase.residue == 2
    assert phase.modulus == 6
    assert phase.fraction == Fraction(1, 3)
    assert isclose(abs(phase.character), 1.0, rel_tol=0.0, abs_tol=1e-12)


def test_equivalent_phases_can_use_different_moduli():
    assert ModularPhase(1, 2).equivalent(ModularPhase(2, 4))
    assert not ModularPhase(1, 3).equivalent(ModularPhase(1, 2))


def test_relational_phase_law_encodes_one_displacement_across_channels():
    law = RelationalPhaseLaw(
        (
            PhaseChannel("parity", 2),
            PhaseChannel("triad", 3),
            PhaseChannel("wheel", 5),
        )
    )
    assert law.encode(17) == (
        ModularPhase(1, 2),
        ModularPhase(2, 3),
        ModularPhase(2, 5),
    )


def test_phase_channel_hit_vector_is_exact():
    law = RelationalPhaseLaw(
        (
            PhaseChannel("a", 4, target=1),
            PhaseChannel("b", 6, target=5),
        )
    )
    assert law.hit_vector(5) == (True, True)
    assert law.hit_vector(9) == (True, False)




def test_phase_observation_binds_signature_hits_and_common_clock():
    law = RelationalPhaseLaw(
        (
            PhaseChannel("a", 4, target=1),
            PhaseChannel("b", 6, target=5),
        )
    )
    observation = law.observe(5)
    assert observation.displacement == 5
    assert observation.signature == (ModularPhase(1, 4), ModularPhase(5, 6))
    assert observation.hits == (True, True)
    assert observation.common_modulus == 12
    assert law.refinement_tower.moduli == (4, 12)

def test_generalized_crt_merges_compatible_classes():
    merged = merge_congruences(Congruence(1, 4), Congruence(3, 6))
    assert merged == Congruence(9, 12)


def test_generalized_crt_rejects_incompatible_classes():
    assert merge_congruences(Congruence(1, 4), Congruence(2, 6)) is None


def test_merge_many_congruences_and_density():
    channels = (
        PhaseChannel("a", 4, target=1),
        PhaseChannel("b", 6, target=3),
        PhaseChannel("c", 5, target=4),
    )
    merged = merge_many_congruences(
        tuple(Congruence(channel.target, channel.modulus) for channel in channels)
    )
    assert merged == Congruence(9, 60)
    assert joint_hit_density(channels) == Fraction(1, 60)


def test_incompatible_joint_density_is_zero():
    channels = (
        PhaseChannel("a", 4, target=1),
        PhaseChannel("b", 6, target=2),
    )
    assert joint_hit_density(channels) == 0


def test_refinement_tower_tracks_lcm_and_branching():
    tower = PhaseRefinementTower((2, 3, 6, 5, 10))
    assert tower.moduli == (2, 6, 6, 30, 30)
    assert tower.branching == (2, 3, 1, 5, 1)
    assert tower.final_modulus == 30


def test_finite_orbit_detects_pure_cycle():
    trace = trace_finite_orbit(0, lambda x: (x + 1) % 4)
    assert trace.prefix == ()
    assert trace.cycle == (0, 1, 2, 3)
    assert trace.preperiod == 0
    assert trace.period == 4


def test_finite_orbit_supports_nonzero_preperiod():
    transition = {0: 1, 1: 2, 2: 3, 3: 2}.__getitem__
    trace = trace_finite_orbit(0, transition)
    assert trace.prefix == (0, 1)
    assert trace.cycle == (2, 3)
