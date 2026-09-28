from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Sequence

from .chromosome import (
    Chromosome,
    ChromosomeTransform,
    decode_chromosome,
    encode_chromosome,
    lift_chromosome_operator,
)
from .control import (
    MatchedOrderComparison,
    MatchedPhaseWordController,
    PhaseOrderBinding,
    compare_matched_orders,
)
from .phase import PhaseObservation, RelationalPhaseLaw
from .experiments import MatchedPermutationExperiment, run_matched_permutation_experiment


@dataclass(frozen=True, slots=True)
class ChromosomePhaseBinding:
    name: str
    transform: ChromosomeTransform
    channel_index: int

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("chromosome phase binding name is required")
        if self.channel_index < 0:
            raise ValueError("channel_index must be non-negative")


@dataclass(frozen=True, slots=True)
class ChromosomePhaseRun:
    observation: PhaseObservation
    ordered_operator_names: tuple[str, ...]
    chromosome: Chromosome


@dataclass(frozen=True, slots=True)
class ChromosomeOrderComparison:
    operator_comparison: MatchedOrderComparison
    phase_chromosome: Chromosome
    control_chromosome: Chromosome


def build_chromosome_phase_controller(
    law: RelationalPhaseLaw,
    bindings: Sequence[ChromosomePhaseBinding],
) -> MatchedPhaseWordController:
    lifted = tuple(
        PhaseOrderBinding(
            lift_chromosome_operator(binding.name, binding.transform),
            binding.channel_index,
        )
        for binding in bindings
    )
    return MatchedPhaseWordController(law, lifted)


def run_chromosome_phase(
    chromosome: Chromosome,
    controller: MatchedPhaseWordController,
    observation: PhaseObservation,
) -> ChromosomePhaseRun:
    result = controller.apply(encode_chromosome(chromosome), observation)
    return ChromosomePhaseRun(
        observation=observation,
        ordered_operator_names=result.ordered_operator_names,
        chromosome=decode_chromosome(result.state),
    )


def compare_chromosome_phase_to_control(
    chromosome: Chromosome,
    controller: MatchedPhaseWordController,
    observation: PhaseObservation,
    control_permutation: Sequence[int],
) -> ChromosomeOrderComparison:
    phase_word = controller.ordered_word(observation)
    control_word = controller.word_from_permutation(control_permutation)

    comparison = compare_matched_orders(
        encode_chromosome(chromosome),
        phase_word,
        control_word,
    )

    return ChromosomeOrderComparison(
        operator_comparison=comparison,
        phase_chromosome=decode_chromosome(comparison.phase_state),
        control_chromosome=decode_chromosome(comparison.control_state),
    )



def run_chromosome_matched_permutation_experiment(
    chromosome: Chromosome,
    controller: MatchedPhaseWordController,
    observation: PhaseObservation,
    *,
    metric_name: str,
    score: Callable[[Chromosome], float],
    higher_is_better: bool,
    max_permutations: int = 40_320,
) -> MatchedPermutationExperiment:
    """Evaluate phase order against every matched chromosome-operator permutation."""

    return run_matched_permutation_experiment(
        encode_chromosome(chromosome),
        controller,
        observation,
        metric_name=metric_name,
        score=lambda state: float(score(decode_chromosome(state))),
        higher_is_better=higher_is_better,
        max_permutations=max_permutations,
    )
