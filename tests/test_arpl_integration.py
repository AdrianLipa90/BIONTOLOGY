import json
from pathlib import Path

from fractions import Fraction

from biontology.integrations.arpl import ARPLChannelRecord, ARPLPhaseBridge, ARPL_RECORD_SCHEMA, validate_exported_arpl_case
from biontology.control import MatchedPhaseWordController, PhaseOrderBinding
from biontology.core import Operator
from biontology.word_graph import build_phase_word_graph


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



def test_versioned_on_primes_export_record_round_trips_exactly():
    exported = {
        "schema": ARPL_RECORD_SCHEMA,
        "prime": 5,
        "period": 2,
        "target_phase": 1,
        "correction_numerator": 2,
        "correction_denominator": 1,
        "provenance": "AdrianLipa90/On-Primes@fixture",
    }

    record = ARPLChannelRecord.from_exported_record(exported)

    assert record.prime == 5
    assert record.period == 2
    assert record.target_phase == 1
    assert record.correction_ratio == Fraction(2, 1)
    assert record.provenance.endswith("@fixture")


def test_bridge_builds_directly_from_on_primes_export_payload():
    payload = (
        {
            "schema": ARPL_RECORD_SCHEMA,
            "prime": 5,
            "period": 2,
            "target_phase": 1,
            "correction_numerator": 2,
            "correction_denominator": 1,
            "provenance": "p5",
        },
        {
            "schema": ARPL_RECORD_SCHEMA,
            "prime": 7,
            "period": 3,
            "target_phase": 1,
            "correction_numerator": 4,
            "correction_denominator": 3,
            "provenance": "p7",
        },
        {
            "schema": ARPL_RECORD_SCHEMA,
            "prime": 11,
            "period": 5,
            "target_phase": 2,
            "correction_numerator": 8,
            "correction_denominator": 7,
            "provenance": "p11",
        },
    )

    bridge = ARPLPhaseBridge.from_exported_records(
        6,
        payload,
        source_ref="fixture-ref",
    )

    assert bridge.refinement_tower.moduli == (2, 6, 30)
    assert bridge.observe_dyadic_time(1).hits == (True, True, False)
    assert bridge.observe_dyadic_time(2).hits == (False, False, True)


def test_wrong_export_schema_fails_closed():
    payload = {
        "schema": "biontology.arpl-channel-record/v0",
        "prime": 5,
        "period": 2,
        "target_phase": 1,
        "correction_numerator": 2,
        "correction_denominator": 1,
        "provenance": "x",
    }

    try:
        ARPLChannelRecord.from_exported_record(payload)
    except ValueError as exc:
        assert "unsupported" in str(exc)
    else:
        raise AssertionError("wrong bridge schema must fail closed")


def test_malformed_export_record_fails_closed():
    payload = {
        "schema": ARPL_RECORD_SCHEMA,
        "prime": 5,
        "period": 2,
    }

    try:
        ARPLChannelRecord.from_exported_record(payload)
    except ValueError as exc:
        assert "malformed" in str(exc)
    else:
        raise AssertionError("malformed bridge record must fail closed")



def test_canonical_cross_repo_fixture_reconstructs_exact_clock_and_hits():
    fixture_path = Path(__file__).parent / "fixtures" / "arpl_h6_p5_p7_p11_v1.json"
    fixture = json.loads(fixture_path.read_text(encoding="utf-8"))

    bridge = ARPLPhaseBridge.from_exported_records(
        fixture["h"],
        fixture["records"],
        source_ref=fixture["source_ref"],
    )

    assert bridge.refinement_tower.moduli == (2, 6, 30)
    assert bridge.refinement_tower.branching == (2, 3, 5)
    assert bridge.observe_dyadic_time(1).hits == (True, True, False)
    assert bridge.observe_dyadic_time(2).hits == (False, False, True)
    assert tuple(
        channel.weight for channel in bridge.law.channels
    ) == (
        Fraction(2, 1),
        Fraction(4, 3),
        Fraction(8, 7),
    )



def test_noncanonical_exported_target_phase_fails_closed():
    payload = {
        "schema": ARPL_RECORD_SCHEMA,
        "prime": 5,
        "period": 2,
        "target_phase": 3,
        "correction_numerator": 2,
        "correction_denominator": 1,
        "provenance": "x",
    }

    try:
        ARPLChannelRecord.from_exported_record(payload)
    except ValueError as exc:
        assert "already be canonical" in str(exc)
    else:
        raise AssertionError("noncanonical exported target phase must fail closed")



def test_exported_record_rejects_zero_correction_numerator():
    payload = {
        "schema": ARPL_RECORD_SCHEMA,
        "prime": 5,
        "period": 2,
        "target_phase": 1,
        "correction_numerator": 0,
        "correction_denominator": 1,
        "provenance": "x",
    }

    try:
        ARPLChannelRecord.from_exported_record(payload)
    except ValueError as exc:
        assert "numerator" in str(exc)
    else:
        raise AssertionError("zero correction numerator must fail closed")


def test_exported_record_rejects_empty_provenance():
    payload = {
        "schema": ARPL_RECORD_SCHEMA,
        "prime": 5,
        "period": 2,
        "target_phase": 1,
        "correction_numerator": 2,
        "correction_denominator": 1,
        "provenance": "",
    }

    try:
        ARPLChannelRecord.from_exported_record(payload)
    except ValueError as exc:
        assert "provenance" in str(exc)
    else:
        raise AssertionError("empty provenance must fail closed")



def test_multi_h_cross_repo_corpus_reconstructs_exact_phase_geometry():
    fixture_path = Path(__file__).parent / "fixtures" / "arpl_multih_corpus_v1.json"
    corpus = json.loads(fixture_path.read_text(encoding="utf-8"))

    assert corpus["schema"] == "biontology.arpl-multih-corpus/v1"

    for case in corpus["cases"]:
        bridge = ARPLPhaseBridge.from_exported_records(
            case["h"],
            case["records"],
            source_ref=corpus["source_ref"],
        )

        assert list(bridge.refinement_tower.moduli) == case["moduli"]
        assert list(bridge.refinement_tower.branching) == case["branching"]
        assert tuple(record.prime for record in bridge.records) == tuple(case["primes"])

        for r_text, expected_hits in case["probes"].items():
            observation = bridge.observe_dyadic_time(int(r_text))
            assert list(observation.hits) == expected_hits



def test_multi_h_corpus_self_validation_passes_all_cases():
    fixture_path = Path(__file__).parent / "fixtures" / "arpl_multih_corpus_v1.json"
    corpus = json.loads(fixture_path.read_text(encoding="utf-8"))

    reports = [
        validate_exported_arpl_case(
            case,
            source_ref=corpus["source_ref"],
        )
        for case in corpus["cases"]
    ]

    assert len(reports) == 5
    assert sum(report.record_count for report in reports) == 26
    assert all(report.passed for report in reports)
    assert all(report.failures == () for report in reports)


def test_arpl_case_validator_detects_corrupted_refinement_clock():
    fixture_path = Path(__file__).parent / "fixtures" / "arpl_multih_corpus_v1.json"
    corpus = json.loads(fixture_path.read_text(encoding="utf-8"))
    case = dict(corpus["cases"][0])
    case["moduli"] = list(case["moduli"])
    case["moduli"][-1] += 1

    report = validate_exported_arpl_case(
        case,
        source_ref=corpus["source_ref"],
    )

    assert report.passed is False
    assert any("refinement moduli mismatch" in failure for failure in report.failures)


def test_arpl_case_validator_detects_corrupted_probe_vector():
    fixture_path = Path(__file__).parent / "fixtures" / "arpl_multih_corpus_v1.json"
    corpus = json.loads(fixture_path.read_text(encoding="utf-8"))
    case = dict(corpus["cases"][1])
    case["probes"] = dict(case["probes"])
    case["probes"]["0"] = list(case["probes"]["0"])
    case["probes"]["0"][0] = not case["probes"]["0"][0]

    report = validate_exported_arpl_case(
        case,
        source_ref=corpus["source_ref"],
    )

    assert report.passed is False
    assert any("probe mismatch" in failure for failure in report.failures)


def test_arpl_case_validator_rejects_nonboolean_probe_payload():
    fixture_path = Path(__file__).parent / "fixtures" / "arpl_multih_corpus_v1.json"
    corpus = json.loads(fixture_path.read_text(encoding="utf-8"))
    case = dict(corpus["cases"][2])
    case["probes"] = dict(case["probes"])
    case["probes"]["0"] = [1, 0, 0, 0, 0, 0]

    report = validate_exported_arpl_case(
        case,
        source_ref=corpus["source_ref"],
    )

    assert report.passed is False
    assert any("malformed probe hits" in failure for failure in report.failures)


def test_dyadic_h_shift_is_a_time_origin_conjugacy_in_multi_h_corpus():
    fixture_path = Path(__file__).parent / "fixtures" / "arpl_multih_corpus_v1.json"
    corpus = json.loads(fixture_path.read_text(encoding="utf-8"))
    by_h = {case["h"]: case for case in corpus["cases"]}

    bridge6 = ARPLPhaseBridge.from_exported_records(
        6,
        by_h[6]["records"],
        source_ref=corpus["source_ref"],
    )
    bridge12 = ARPLPhaseBridge.from_exported_records(
        12,
        by_h[12]["records"],
        source_ref=corpus["source_ref"],
    )

    assert tuple(record.prime for record in bridge6.records) == tuple(
        record.prime for record in bridge12.records
    )
    assert tuple(record.period for record in bridge6.records) == tuple(
        record.period for record in bridge12.records
    )
    assert tuple(record.target_phase for record in bridge12.records) == tuple(
        (record.target_phase - 1) % record.period
        for record in bridge6.records
    )

    operators = tuple(
        Operator(f"C{i}", lambda state: state)
        for i in range(len(bridge6.records))
    )
    bindings = tuple(
        PhaseOrderBinding(operator, i)
        for i, operator in enumerate(operators)
    )

    graph6 = build_phase_word_graph(MatchedPhaseWordController(bridge6.law, bindings))
    graph12 = build_phase_word_graph(MatchedPhaseWordController(bridge12.law, bindings))

    assert graph6.time_shift_offset_to(graph12) == 1
    assert graph6.common_modulus == graph12.common_modulus == 90
    assert graph6.minimal_period == graph12.minimal_period == 90
    assert graph6.distinct_word_count == graph12.distinct_word_count == 34
    assert graph6.node_collision_probability == graph12.node_collision_probability == Fraction(1, 27)
    assert graph6.effective_word_count == graph12.effective_word_count == 27
