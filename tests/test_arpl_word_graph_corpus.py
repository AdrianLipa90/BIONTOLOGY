import json
from fractions import Fraction
from pathlib import Path

from biontology.control import MatchedPhaseWordController, PhaseOrderBinding
from biontology.core import Operator
from biontology.integrations.arpl import ARPLPhaseBridge
from biontology.word_graph import build_phase_word_graph


FIXTURE = Path(__file__).parent / "fixtures" / "arpl_multih_corpus_v1.json"


def neutral_controller(bridge: ARPLPhaseBridge) -> MatchedPhaseWordController:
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


def test_multi_h_phase_word_graph_signatures_are_exact():
    corpus = json.loads(FIXTURE.read_text(encoding="utf-8"))

    expected = {
        6: (90, 90, 34, Fraction(1, 27), Fraction(27, 1)),
        12: (90, 90, 34, Fraction(1, 27), Fraction(27, 1)),
        18: (180, 180, 55, Fraction(427, 16200), Fraction(16200, 427)),
        30: (180, 180, 52, Fraction(139, 5400), Fraction(5400, 139)),
        42: (180, 180, 26, Fraction(773, 16200), Fraction(16200, 773)),
    }

    for case in corpus["cases"]:
        bridge = ARPLPhaseBridge.from_exported_records(
            case["h"],
            case["records"],
            source_ref=corpus["source_ref"],
        )
        graph = build_phase_word_graph(neutral_controller(bridge))

        assert (
            graph.common_modulus,
            graph.minimal_period,
            graph.distinct_word_count,
            graph.node_collision_probability,
            graph.effective_word_count,
        ) == expected[case["h"]]


def test_only_declared_dyadic_pair_is_one_tick_conjugate_in_current_corpus():
    corpus = json.loads(FIXTURE.read_text(encoding="utf-8"))
    graphs = {}

    for case in corpus["cases"]:
        bridge = ARPLPhaseBridge.from_exported_records(
            case["h"],
            case["records"],
            source_ref=corpus["source_ref"],
        )
        graphs[case["h"]] = build_phase_word_graph(neutral_controller(bridge))

    assert graphs[6].time_shift_offset_to(graphs[12]) == 1

    for h in (18, 30, 42):
        assert graphs[6].time_shift_offset_to(graphs[h]) is None
        assert graphs[12].time_shift_offset_to(graphs[h]) is None
