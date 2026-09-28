import json
from pathlib import Path

from biontology.control import MatchedPhaseWordController, PhaseOrderBinding
from biontology.core import Operator
from biontology.integrations.arpl import ARPLPhaseBridge
from biontology.phase import joint_hit_density
from biontology.word_graph import build_phase_word_graph


FIXTURE = Path(__file__).parent / "fixtures" / "arpl_multih_corpus_v1.json"


def _neutral_controller(bridge: ARPLPhaseBridge) -> MatchedPhaseWordController:
    operators = tuple(
        Operator(f"C{i}", lambda state: state)
        for i in range(len(bridge.records))
    )
    return MatchedPhaseWordController(
        bridge.law,
        tuple(
            PhaseOrderBinding(operator, i)
            for i, operator in enumerate(operators)
        ),
    )


def _graphs():
    corpus = json.loads(FIXTURE.read_text(encoding="utf-8"))
    out = {}
    for case in corpus["cases"]:
        bridge = ARPLPhaseBridge.from_exported_records(
            case["h"],
            case["records"],
            source_ref=corpus["source_ref"],
        )
        out[case["h"]] = (
            bridge,
            build_phase_word_graph(_neutral_controller(bridge)),
        )
    return out


def test_common_clock_word_graph_does_not_require_all_target_joint_hit():
    graphs = _graphs()

    # Current multi-h corpus is deliberately useful as a negative control:
    # no case has one tick satisfying every target congruence at once.
    for h, (bridge, graph) in graphs.items():
        assert joint_hit_density(bridge.law.channels) == 0, h

        # The absence of an ALL_TARGET_JOINT_HIT must not erase the
        # COMMON_CLOCK_STATE space used by target-relative phase ordering.
        assert graph.common_modulus == bridge.refinement_tower.final_modulus
        assert graph.common_modulus > 0
        assert graph.minimal_period > 0
        assert graph.distinct_word_count > 1


def test_time_origin_gauge_equivalence_survives_zero_joint_hit_density():
    graphs = _graphs()
    bridge6, graph6 = graphs[6]
    bridge12, graph12 = graphs[12]

    assert joint_hit_density(bridge6.law.channels) == 0
    assert joint_hit_density(bridge12.law.channels) == 0

    # h=6 and h=12 are the same finite neutral ordering grammar up to
    # a one-tick time-origin shift even though neither has an all-target hit.
    assert graph6.time_shift_offset_to(graph12) == 1
    assert graph6.common_modulus == graph12.common_modulus == 90
    assert graph6.minimal_period == graph12.minimal_period == 90
    assert graph6.distinct_word_count == graph12.distinct_word_count == 34
    assert graph6.node_collision_probability == graph12.node_collision_probability
    assert graph6.effective_word_count == graph12.effective_word_count
