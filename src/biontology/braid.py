from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

from .control import MatchedPhaseWordController
from .core import Operator, RelationalState, apply_word, structural_signature
from .word_graph import BehaviorQuotientGraph, PhaseWordGraph, build_phase_word_graph, quotient_phase_word_graph_by_behavior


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



@dataclass(frozen=True, slots=True)
class InverseRelationResult:
    forward_name: str
    inverse_name: str
    forward_then_inverse_equal: bool
    inverse_then_forward_equal: bool

    @property
    def passed(self) -> bool:
        return (
            self.forward_then_inverse_equal
            and self.inverse_then_forward_equal
        )


@dataclass(frozen=True, slots=True)
class BraidRepresentationReport:
    relation_report: BraidValidationReport
    inverse_failures: tuple[tuple[int, int], ...]
    closure_failures: tuple[tuple[int, int, str], ...] = ()

    @property
    def passed(self) -> bool:
        return (
            self.relation_report.passed
            and not self.inverse_failures
            and not self.closure_failures
        )


def check_inverse_pair(
    state: RelationalState,
    forward: Operator,
    inverse: Operator,
) -> InverseRelationResult:
    """Check two-sided inverse behaviour on one declared state."""

    original = structural_signature(state)
    forward_then_inverse = structural_signature(
        apply_word(state, (forward, inverse))
    )
    inverse_then_forward = structural_signature(
        apply_word(state, (inverse, forward))
    )

    return InverseRelationResult(
        forward_name=forward.name,
        inverse_name=inverse.name,
        forward_then_inverse_equal=(forward_then_inverse == original),
        inverse_then_forward_equal=(inverse_then_forward == original),
    )


def validate_braid_representation(
    states: Sequence[RelationalState],
    generators: Sequence[Operator],
    inverses: Sequence[Operator],
) -> BraidRepresentationReport:
    """Validate Artin relations plus supplied two-sided inverses on a finite domain."""

    states = tuple(states)
    generators = tuple(generators)
    inverses = tuple(inverses)

    if len(generators) != len(inverses):
        raise ValueError("each braid generator requires one supplied inverse")

    relation_report = validate_braid_relations(states, generators)
    inverse_failures: list[tuple[int, int]] = []
    closure_failures: list[tuple[int, int, str]] = []
    domain_signatures = {
        structural_signature(state)
        for state in states
    }

    for state_index, state in enumerate(states):
        for generator_index, (generator, inverse) in enumerate(
            zip(generators, inverses)
        ):
            if not check_inverse_pair(
                state,
                generator,
                inverse,
            ).passed:
                inverse_failures.append((state_index, generator_index))

            if structural_signature(generator(state)) not in domain_signatures:
                closure_failures.append((state_index, generator_index, "generator"))
            if structural_signature(inverse(state)) not in domain_signatures:
                closure_failures.append((state_index, generator_index, "inverse"))

    return BraidRepresentationReport(
        relation_report=relation_report,
        inverse_failures=tuple(inverse_failures),
        closure_failures=tuple(closure_failures),
    )



@dataclass(frozen=True, slots=True)
class PhaseBraidWordReport:
    """Validate that a phase-word graph is built from a declared braid representation."""

    representation_report: BraidRepresentationReport
    word_graph: PhaseWordGraph
    behavior_quotient: BehaviorQuotientGraph
    generator_binding_failures: tuple[int, ...]

    @property
    def passed(self) -> bool:
        return (
            self.representation_report.passed
            and not self.generator_binding_failures
        )


def validate_phase_braid_word_graph(
    controller: MatchedPhaseWordController,
    states: Sequence[RelationalState],
    generators: Sequence[Operator],
    inverses: Sequence[Operator],
) -> PhaseBraidWordReport:
    """Gate phase-selected words into braid terminology on a declared finite domain."""

    states = tuple(states)
    generators = tuple(generators)
    inverses = tuple(inverses)

    generator_binding_failures = tuple(
        index
        for index, binding in enumerate(controller.bindings)
        if not any(binding.operator is generator for generator in generators)
    )

    representation_report = validate_braid_representation(
        states,
        generators,
        inverses,
    )
    word_graph = build_phase_word_graph(controller)
    behavior_quotient = quotient_phase_word_graph_by_behavior(
        controller,
        states,
    )

    return PhaseBraidWordReport(
        representation_report=representation_report,
        word_graph=word_graph,
        behavior_quotient=behavior_quotient,
        generator_binding_failures=generator_binding_failures,
    )
