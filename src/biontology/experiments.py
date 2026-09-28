from __future__ import annotations

from dataclasses import dataclass
from itertools import permutations
from math import factorial, isfinite
from typing import Callable

from .control import MatchedPhaseWordController
from .core import RelationalState, apply_word, structural_signature
from .phase import PhaseObservation


ScoreFunction = Callable[[RelationalState], float]


@dataclass(frozen=True, slots=True)
class MatchedPermutationOutcome:
    permutation: tuple[int, ...]
    operator_names: tuple[str, ...]
    score: float
    structural_signature: tuple[frozenset[str], frozenset[object]]


@dataclass(frozen=True, slots=True)
class MatchedPermutationExperiment:
    metric_name: str
    higher_is_better: bool
    phase_permutation: tuple[int, ...]
    phase_score: float
    outcomes: tuple[MatchedPermutationOutcome, ...]

    @property
    def control_outcomes(self) -> tuple[MatchedPermutationOutcome, ...]:
        return tuple(
            outcome
            for outcome in self.outcomes
            if outcome.permutation != self.phase_permutation
        )

    @property
    def controls_better_than_phase(self) -> int:
        if self.higher_is_better:
            return sum(outcome.score > self.phase_score for outcome in self.control_outcomes)
        return sum(outcome.score < self.phase_score for outcome in self.control_outcomes)

    @property
    def controls_equal_to_phase(self) -> int:
        return sum(outcome.score == self.phase_score for outcome in self.control_outcomes)

    @property
    def controls_worse_than_phase(self) -> int:
        return (
            len(self.control_outcomes)
            - self.controls_better_than_phase
            - self.controls_equal_to_phase
        )

    @property
    def phase_is_unique_optimum(self) -> bool:
        return (
            self.controls_better_than_phase == 0
            and self.controls_equal_to_phase == 0
        )


def run_matched_permutation_experiment(
    state: RelationalState,
    controller: MatchedPhaseWordController,
    observation: PhaseObservation,
    *,
    metric_name: str,
    score: ScoreFunction,
    higher_is_better: bool,
    max_permutations: int = 40_320,
) -> MatchedPermutationExperiment:
    """Exhaustively compare phase order against the full matched permutation null.

    Every candidate contains exactly the same concrete operator occurrences.
    The only changed variable is occurrence order.
    """

    if not metric_name:
        raise ValueError("metric_name is required")
    if max_permutations <= 0:
        raise ValueError("max_permutations must be positive")

    n = len(controller.bindings)
    total = factorial(n)
    if total > max_permutations:
        raise ValueError(
            f"matched permutation space has {total} words; "
            f"limit is {max_permutations}"
        )

    phase_permutation = controller.ordered_indices(observation)
    outcomes: list[MatchedPermutationOutcome] = []

    for permutation in permutations(range(n)):
        word = controller.word_from_permutation(permutation)
        out = apply_word(state, word)
        value = float(score(out))
        if not isfinite(value):
            raise ValueError("score function must return a finite value")
        signature = structural_signature(out)
        outcomes.append(
            MatchedPermutationOutcome(
                permutation=tuple(permutation),
                operator_names=tuple(operator.name for operator in word),
                score=value,
                structural_signature=signature,
            )
        )

    phase_outcome = next(
        outcome
        for outcome in outcomes
        if outcome.permutation == phase_permutation
    )

    return MatchedPermutationExperiment(
        metric_name=metric_name,
        higher_is_better=bool(higher_is_better),
        phase_permutation=phase_permutation,
        phase_score=phase_outcome.score,
        outcomes=tuple(outcomes),
    )
