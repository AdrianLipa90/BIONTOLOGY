from fractions import Fraction

from biontology.integrations.arpl import ARPLChannelRecord, ARPLPhaseBridge


def fixture_bridge() -> ARPLPhaseBridge:
    return ARPLPhaseBridge.from_records(
        6,
        (
            ARPLChannelRecord(
                prime=5,
                period=2,
                target_phase=1,
                correction_ratio=Fraction(2, 1),
                provenance="On-Primes:quadruplet_observable_period/twin_quadratic_hit_phase",
            ),
            ARPLChannelRecord(
                prime=7,
                period=3,
                target_phase=1,
                correction_ratio=Fraction(4, 3),
                provenance="On-Primes:quadruplet_observable_period/twin_quadratic_hit_phase",
            ),
            ARPLChannelRecord(
                prime=11,
                period=5,
                target_phase=2,
                correction_ratio=Fraction(8, 7),
                provenance="On-Primes:quadruplet_observable_period/twin_quadratic_hit_phase",
            ),
        ),
        source_ref="feat/arithmetic-relational-phase-law-v0.1",
    )


def test_arpl_bridge_preserves_exact_periods_targets_and_weights():
    bridge = fixture_bridge()
    law = bridge.law

    assert tuple(channel.name for channel in law.channels) == ("p5", "p7", "p11")
    assert tuple(channel.modulus for channel in law.channels) == (2, 3, 5)
    assert tuple(channel.target for channel in law.channels) == (1, 1, 2)
    assert tuple(channel.weight for channel in law.channels) == (
        Fraction(2, 1),
        Fraction(4, 3),
        Fraction(8, 7),
    )


def test_arpl_bridge_reproduces_phase_clock_refinement():
    bridge = fixture_bridge()

    assert bridge.refinement_tower.moduli == (2, 6, 30)
    assert bridge.refinement_tower.branching == (2, 3, 5)
    assert bridge.law.common_modulus == 30


def test_arpl_bridge_observes_dyadic_time_without_prime_recomputation():
    bridge = fixture_bridge()

    at_r1 = bridge.observe_dyadic_time(1)
    at_r2 = bridge.observe_dyadic_time(2)

    assert at_r1.hits == (True, True, False)
    assert at_r2.hits == (False, False, True)


def test_arpl_bridge_preserves_provenance_manifest():
    bridge = fixture_bridge()
    manifest = bridge.provenance_manifest()

    assert tuple(prime for prime, _ in manifest) == (5, 7, 11)
    assert all("On-Primes" in provenance for _, provenance in manifest)


def test_arpl_bridge_rejects_duplicate_prime_labels():
    record = ARPLChannelRecord(5, 2, 1)

    try:
        ARPLPhaseBridge.from_records(6, (record, record))
    except ValueError as exc:
        assert "distinct prime labels" in str(exc)
    else:
        raise AssertionError("duplicate prime labels must fail closed")


def test_arpl_bridge_rejects_negative_time():
    bridge = fixture_bridge()

    try:
        bridge.observe_dyadic_time(-1)
    except ValueError as exc:
        assert "non-negative" in str(exc)
    else:
        raise AssertionError("negative dyadic time must fail")
