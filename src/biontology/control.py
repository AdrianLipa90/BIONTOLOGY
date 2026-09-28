from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Sequence

from .core import Operator, RelationalState, apply_word, structural_signature
from .phase import PhaseObservation, RelationalPhaseLaw


@dataclass(frozen=True, slots=True)
class PhaseOrderBinding:
    """Bind one frozen operator occurrence to one phase channel."""

    operator: Operator
    channel_index: int

    def __post_init__(self) -> None:
        if self.channel_index < 0:
            raise ValueError("channel_index must be non-negative")


@dataclass(frozen=True, slots=True)
class PhaseRank:
    """Exact ranking record for one operator occurrence."""

    operator_name: str
    channel_index: int
    circular_distance: Fraction
    original_index: int


@dataclass(frozen=True, slots=True)
class PhaseControlledResult:
    """Result of applying one phase-ordered matched operator multiset."""

    observation: PhaseObservation
    ordered_operator_names: tuple[str, ...]
    ranks: tuple[PhaseRank, ...]
    state: RelationalState


@dataclass(frozen=True, slots=True)
class MatchedPhaseWordController:
    """Order a frozen operator multiset by exact phase-to-target alignment.

    The controller is deliberately conservative: it may only permute the supplied
    operator occurrences. It cannot add, remove, duplicate, or reparameterize
    operators. This makes phase ordering separable from operator-selection effects.
    """

    law: RelationalPhaseLaw
    bindings: tuple[PhaseOrderBinding, ...]

    def __post_init__(self) -> None:
        channel_count = len(self.law.channels)
        for binding in self.bindings:
            if binding.channel_index >= channel_count:
                raise ValueError("binding channel_index is outside the phase law")

    @staticmethod
    def _circular_distance(left: Fraction, right: Fraction) -> Fraction:
        """Shortest exact distance on Q/Z, measured in turns in [0, 1/2]."""
        delta = abs(left - right)
        return min(delta, Fraction(1, 1) - delta)

    def rank(self, observation: PhaseObservation) -> tuple[PhaseRank, ...]:
        if len(observation.signature) != len(self.law.channels):
            raise ValueError("observation signature does not match controller phase law")

        ranked: list[PhaseRank] = []
        for index, binding in enumerate(self.bindings):
            channel = self.law.channels[binding.channel_index]
            observed = observation.signature[binding.channel_index].fraction
            target = channel.target_phase.fraction
            ranked.append(
                PhaseRank(
                    operator_name=binding.operator.name,
                    channel_index=binding.channel_index,
                    circular_distance=self._circular_distance(observed, target),
                    original_index=index,
                )
            )
        return tuple(ranked)

    def ordered_indices(self, observation: PhaseObservation) -> tuple[int, ...]:
        ranks = self.rank(observation)
        return tuple(
            sorted(
                range(len(self.bindings)),
                key=lambda i: (
                    ranks[i].circular_distance,
                    ranks[i].channel_index,
                    ranks[i].original_index,
                ),
            )
        )

    def ordered_bindings(
        self,
        observation: PhaseObservation,
    ) -> tuple[PhaseOrderBinding, ...]:
        return tuple(self.bindings[i] for i in self.ordered_indices(observation))

    @property
    def frozen_word(self) -> tuple[Operator, ...]:
        return tuple(binding.operator for binding in self.bindings)

    def word_from_permutation(self, permutation: Sequence[int]) -> tuple[Operator, ...]:
        permutation = tuple(int(i) for i in permutation)
        expected = tuple(range(len(self.bindings)))
        if tuple(sorted(permutation)) != expected:
            raise ValueError("control permutation must contain every binding index exactly once")
        return tuple(self.bindings[i].operator for i in permutation)

    def ordered_word(self, observation: PhaseObservation) -> tuple[Operator, ...]:
        return tuple(binding.operator for binding in self.ordered_bindings(observation))

    def apply(
        self,
        state: RelationalState,
        observation: PhaseObservation,
    ) -> PhaseControlledResult:
        ranks = self.rank(observation)
        order = self.ordered_indices(observation)
        ordered = tuple(self.bindings[i] for i in order)
        word = tuple(binding.operator for binding in ordered)
        out = apply_word(state, word)
        ordered_ranks = tuple(ranks[i] for i in order)

        return PhaseControlledResult(
            observation=observation,
            ordered_operator_names=tuple(operator.name for operator in word),
            ranks=ordered_ranks,
            state=out,
        )


def same_operator_multiset(
    before: Sequence[Operator],
    after: Sequence[Operator],
) -> bool:
    """Identity-preserving multiset comparison for executable operator objects."""

    if len(before) != len(after):
        return False

    remaining = list(after)
    for operator in before:
        for index, candidate in enumerate(remaining):
            if candidate is operator:
                remaining.pop(index)
                break
        else:
            return False
    return not remaining



@dataclass(frozen=True, slots=True)
class MatchedOrderComparison:
    """Matched-multiset A/B result for isolating operator-order effects."""

    phase_order_names: tuple[str, ...]
    control_order_names: tuple[str, ...]
    phase_state: RelationalState
    control_state: RelationalState
    structurally_equal: bool


def compare_matched_orders(
    state: RelationalState,
    phase_word: Sequence[Operator],
    control_word: Sequence[Operator],
) -> MatchedOrderComparison:
    """Compare two orderings only when they contain identical operator objects."""

    phase_word = tuple(phase_word)
    control_word = tuple(control_word)

    if not same_operator_multiset(phase_word, control_word):
        raise ValueError("phase and control words must contain the same operator multiset")

    phase_state = apply_word(state, phase_word)
    control_state = apply_word(state, control_word)

    return MatchedOrderComparison(
        phase_order_names=tuple(operator.name for operator in phase_word),
        control_order_names=tuple(operator.name for operator in control_word),
        phase_state=phase_state,
        control_state=control_state,
        structurally_equal=(
            structural_signature(phase_state)
            == structural_signature(control_state)
        ),
    )
