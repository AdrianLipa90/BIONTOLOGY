from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

from .core import Operator, RelationalState, apply_word, structural_signature


@dataclass(frozen=True, slots=True)
class OperatorRelationResult:
    left_word: tuple[str, ...]
    right_word: tuple[str, ...]
    left_state: RelationalState
    right_state: RelationalState
    structurally_equal: bool


@dataclass(frozen=True, slots=True)
class BraidValidationReport:
    generator_names: tuple[str, ...]
    state_count: int
    adjacent_braid_failures: tuple[tuple[int, int, int], ...]
    distant_commutation_failures: tuple[tuple[int, int, int], ...]

    @property
    def passed(self) -> bool:
        return (
            not self.adjacent_braid_failures
            and not self.distant_commutation_failures
        )


def check_braid_relation(
    state: RelationalState,
    left: Operator,
    right: Operator,
) -> OperatorRelationResult:
    """Check the Artin relation left-right-left == right-left-right on one state."""

    left_word = (left, right, left)
    right_word = (right, left, right)
    left_state = apply_word(state, left_word)
    right_state = apply_word(state, right_word)

    return OperatorRelationResult(
        left_word=tuple(operator.name for operator in left_word),
        right_word=tuple(operator.name for operator in right_word),
        left_state=left_state,
        right_state=right_state,
        structurally_equal=(
            structural_signature(left_state)
            == structural_signature(right_state)
        ),
    )


def check_commutation_relation(
    state: RelationalState,
    left: Operator,
    right: Operator,
) -> OperatorRelationResult:
    """Check left-right == right-left on one state."""

    left_word = (left, right)
    right_word = (right, left)
    left_state = apply_word(state, left_word)
    right_state = apply_word(state, right_word)

    return OperatorRelationResult(
        left_word=tuple(operator.name for operator in left_word),
        right_word=tuple(operator.name for operator in right_word),
        left_state=left_state,
        right_state=right_state,
        structurally_equal=(
            structural_signature(left_state)
            == structural_signature(right_state)
        ),
    )


def validate_braid_relations(
    states: Sequence[RelationalState],
    generators: Sequence[Operator],
) -> BraidValidationReport:
    """Validate the Artin braid relations over a declared finite state set.

    Adjacent generators sigma_i, sigma_{i+1} must satisfy
    sigma_i sigma_{i+1} sigma_i = sigma_{i+1} sigma_i sigma_{i+1}.

    Distant generators with |i-j| >= 2 must commute.

    This validates relations on the supplied states only. It does not establish
    generator invertibility or a global group representation outside that domain.
    """

    states = tuple(states)
    generators = tuple(generators)

    if not states:
        raise ValueError("at least one validation state is required")
    if not generators:
        raise ValueError("at least one generator is required")

    adjacent_failures: list[tuple[int, int, int]] = []
    distant_failures: list[tuple[int, int, int]] = []

    for state_index, state in enumerate(states):
        for i in range(len(generators) - 1):
            if not check_braid_relation(
                state,
                generators[i],
                generators[i + 1],
            ).structurally_equal:
                adjacent_failures.append((state_index, i, i + 1))

        for i in range(len(generators)):
            for j in range(i + 2, len(generators)):
                if not check_commutation_relation(
                    state,
                    generators[i],
                    generators[j],
                ).structurally_equal:
                    distant_failures.append((state_index, i, j))

    return BraidValidationReport(
        generator_names=tuple(generator.name for generator in generators),
        state_count=len(states),
        adjacent_braid_failures=tuple(adjacent_failures),
        distant_commutation_failures=tuple(distant_failures),
    )
