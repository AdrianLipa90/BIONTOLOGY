from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Generic, Hashable, Mapping, Sequence, TypeVar

from .core import Relation, RelationalState, preserves_relations, structural_signature


S = TypeVar("S")
T = TypeVar("T")
K = TypeVar("K", bound=Hashable)


@dataclass(frozen=True, slots=True)
class NamedTransition(Generic[S]):
    """Named deterministic transition on one declared state domain."""

    name: str
    transform: Callable[[S], S]

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("transition name is required")


@dataclass(frozen=True, slots=True)
class MorphismFailure:
    kind: str
    state_index: int | None = None
    operator_name: str | None = None
    detail: str = ""


@dataclass(frozen=True, slots=True)
class FiniteOperatorMorphismReport:
    source_size: int
    target_size: int
    operator_names: tuple[str, ...]
    failures: tuple[MorphismFailure, ...]
    injective: bool
    surjective: bool
    inverse_roundtrip: bool | None

    @property
    def commuting_passed(self) -> bool:
        blocked = {
            "operator_signature",
            "source_duplicate",
            "target_duplicate",
            "source_domain",
            "target_domain",
            "forward_domain",
            "commuting",
        }
        return not any(failure.kind in blocked for failure in self.failures)

    @property
    def homomorphism_passed(self) -> bool:
        return self.commuting_passed

    @property
    def embedding_passed(self) -> bool:
        return self.homomorphism_passed and self.injective

    @property
    def bijective_homomorphism_passed(self) -> bool:
        return self.homomorphism_passed and self.injective and self.surjective

    @property
    def isomorphism_passed(self) -> bool:
        return (
            self.bijective_homomorphism_passed
            and self.inverse_roundtrip is True
        )


def _indexed_domain(
    states: Sequence[S],
    key: Callable[[S], Hashable],
    *,
    label: str,
) -> tuple[tuple[S, ...], dict[Hashable, int], tuple[MorphismFailure, ...]]:
    frozen = tuple(states)
    index: dict[Hashable, int] = {}
    failures: list[MorphismFailure] = []

    for i, state in enumerate(frozen):
        state_key = key(state)
        if state_key in index:
            failures.append(
                MorphismFailure(
                    kind=f"{label}_duplicate",
                    state_index=i,
                    detail=f"duplicate state key also occurs at index {index[state_key]}",
                )
            )
        else:
            index[state_key] = i

    return frozen, index, tuple(failures)


def validate_finite_operator_morphism(
    source_states: Sequence[S],
    target_states: Sequence[T],
    source_operators: Mapping[str, Callable[[S], S]],
    target_operators: Mapping[str, Callable[[T], T]],
    forward: Callable[[S], T],
    *,
    source_key: Callable[[S], Hashable],
    target_key: Callable[[T], Hashable],
    inverse: Callable[[T], S] | None = None,
) -> FiniteOperatorMorphismReport:
    """Validate a finite operator commuting diagram without semantic promotion.

    Required commuting condition for every declared source state x and operator O:

        F(O_source(x)) == O_target(F(x))

    Equality and domain membership are evaluated through caller-supplied canonical
    key functions.  The report separately records injectivity, surjectivity and
    optional two-sided inverse round trips.
    """

    source, source_index, source_duplicates = _indexed_domain(
        source_states,
        source_key,
        label="source",
    )
    target, target_index, target_duplicates = _indexed_domain(
        target_states,
        target_key,
        label="target",
    )

    failures: list[MorphismFailure] = [
        *source_duplicates,
        *target_duplicates,
    ]

    source_names = tuple(source_operators.keys())
    target_names = tuple(target_operators.keys())

    if set(source_names) != set(target_names):
        failures.append(
            MorphismFailure(
                kind="operator_signature",
                detail=(
                    f"source operators {sorted(source_names)!r} != "
                    f"target operators {sorted(target_names)!r}"
                ),
            )
        )

    shared_names = tuple(
        name for name in source_names if name in target_operators
    )

    forward_keys: list[Hashable] = []

    for i, state in enumerate(source):
        mapped = forward(state)
        mapped_key = target_key(mapped)
        forward_keys.append(mapped_key)

        if mapped_key not in target_index:
            failures.append(
                MorphismFailure(
                    kind="forward_domain",
                    state_index=i,
                    detail="forward map leaves declared target domain",
                )
            )

        for name in shared_names:
            source_next = source_operators[name](state)
            source_next_key = source_key(source_next)
            if source_next_key not in source_index:
                failures.append(
                    MorphismFailure(
                        kind="source_domain",
                        state_index=i,
                        operator_name=name,
                        detail="source operator leaves declared source domain",
                    )
                )

            target_next = target_operators[name](mapped)
            target_next_key = target_key(target_next)
            if target_next_key not in target_index:
                failures.append(
                    MorphismFailure(
                        kind="target_domain",
                        state_index=i,
                        operator_name=name,
                        detail="target operator leaves declared target domain",
                    )
                )

            mapped_source_next = forward(source_next)
            if target_key(mapped_source_next) != target_next_key:
                failures.append(
                    MorphismFailure(
                        kind="commuting",
                        state_index=i,
                        operator_name=name,
                        detail="F(O_source(x)) != O_target(F(x))",
                    )
                )

    injective = len(set(forward_keys)) == len(forward_keys)
    if not injective:
        failures.append(
            MorphismFailure(
                kind="injectivity",
                detail="forward map has collisions on the declared source domain",
            )
        )

    target_keys = set(target_index)
    image_keys = set(forward_keys)
    surjective = image_keys == target_keys
    if not surjective:
        missing = target_keys - image_keys
        failures.append(
            MorphismFailure(
                kind="surjectivity",
                detail=f"{len(missing)} declared target states are outside the image",
            )
        )

    inverse_roundtrip: bool | None = None
    if inverse is not None:
        inverse_roundtrip = True

        for i, state in enumerate(source):
            recovered = inverse(forward(state))
            if source_key(recovered) != source_key(state):
                inverse_roundtrip = False
                failures.append(
                    MorphismFailure(
                        kind="inverse_source",
                        state_index=i,
                        detail="inverse(forward(x)) != x",
                    )
                )

        for j, state in enumerate(target):
            recovered = forward(inverse(state))
            if target_key(recovered) != target_key(state):
                inverse_roundtrip = False
                failures.append(
                    MorphismFailure(
                        kind="inverse_target",
                        state_index=j,
                        detail="forward(inverse(y)) != y",
                    )
                )

    return FiniteOperatorMorphismReport(
        source_size=len(source),
        target_size=len(target),
        operator_names=shared_names,
        failures=tuple(failures),
        injective=injective,
        surjective=surjective,
        inverse_roundtrip=inverse_roundtrip,
    )



@dataclass(frozen=True, slots=True)
class FiniteRelationalMorphismReport:
    operator_report: FiniteOperatorMorphismReport
    failures: tuple[MorphismFailure, ...]
    node_map_injective: bool
    node_map_surjective: bool
    inverse_node_roundtrip: bool | None

    @property
    def relation_homomorphism_passed(self) -> bool:
        blocked = {
            "node_map_totality",
            "node_map_codomain",
            "relation_preservation",
        }
        return not any(failure.kind in blocked for failure in self.failures)

    @property
    def homomorphism_passed(self) -> bool:
        return (
            self.operator_report.homomorphism_passed
            and self.relation_homomorphism_passed
        )

    @property
    def embedding_passed(self) -> bool:
        return (
            self.homomorphism_passed
            and self.operator_report.injective
            and self.node_map_injective
        )

    @property
    def isomorphism_passed(self) -> bool:
        reverse_blocked = {
            "inverse_node_map_totality",
            "inverse_node_map_codomain",
            "reverse_relation_preservation",
        }
        reverse_relations_pass = not any(
            failure.kind in reverse_blocked
            for failure in self.failures
        )
        return (
            self.operator_report.isomorphism_passed
            and self.relation_homomorphism_passed
            and reverse_relations_pass
            and self.node_map_injective
            and self.node_map_surjective
            and self.inverse_node_roundtrip is True
        )


def _mapped_relation(
    relation: Relation,
    node_map: Mapping[Hashable, Hashable],
) -> Relation:
    return Relation(
        node_map[relation.source],
        node_map[relation.target],
        relation.label,
        relation.orientation,
    )


def validate_finite_relational_morphism(
    source_states: Sequence[RelationalState],
    target_states: Sequence[RelationalState],
    source_operators: Mapping[str, Callable[[RelationalState], RelationalState]],
    target_operators: Mapping[str, Callable[[RelationalState], RelationalState]],
    forward: Callable[[RelationalState], RelationalState],
    *,
    node_map: Mapping[Hashable, Hashable],
    inverse: Callable[[RelationalState], RelationalState] | None = None,
    inverse_node_map: Mapping[Hashable, Hashable] | None = None,
) -> FiniteRelationalMorphismReport:
    """Validate relational structure and operator dynamics on finite domains."""

    source = tuple(source_states)
    target = tuple(target_states)

    operator_report = validate_finite_operator_morphism(
        source,
        target,
        source_operators,
        target_operators,
        forward,
        source_key=structural_signature,
        target_key=structural_signature,
        inverse=inverse,
    )

    failures: list[MorphismFailure] = []

    source_node_universe = frozenset(
        node
        for state in source
        for node in state.nodes
    )
    target_node_universe = frozenset(
        node
        for state in target
        for node in state.nodes
    )

    missing_source_nodes = source_node_universe - set(node_map)
    if missing_source_nodes:
        failures.append(
            MorphismFailure(
                kind="node_map_totality",
                detail=f"{len(missing_source_nodes)} source nodes are unmapped",
            )
        )

    mapped_source_nodes: set[Hashable] = set()
    node_map_well_formed = not missing_source_nodes

    if node_map_well_formed:
        mapped_source_nodes = {
            node_map[node]
            for node in source_node_universe
        }
        outside_target = mapped_source_nodes - target_node_universe
        if outside_target:
            failures.append(
                MorphismFailure(
                    kind="node_map_codomain",
                    detail=f"{len(outside_target)} mapped nodes leave target node universe",
                )
            )

    node_map_injective = (
        node_map_well_formed
        and len(mapped_source_nodes) == len(source_node_universe)
    )
    if not node_map_injective:
        failures.append(
            MorphismFailure(
                kind="node_injectivity",
                detail="node map has collisions or is incomplete",
            )
        )

    node_map_surjective = (
        node_map_well_formed
        and mapped_source_nodes == set(target_node_universe)
    )
    if not node_map_surjective:
        failures.append(
            MorphismFailure(
                kind="node_surjectivity",
                detail="node map does not cover the declared target node universe",
            )
        )

    for i, state in enumerate(source):
        mapped_state = forward(state)

        if not state.nodes.issubset(node_map.keys()):
            failures.append(
                MorphismFailure(
                    kind="node_map_totality",
                    state_index=i,
                    detail="state contains unmapped source nodes",
                )
            )
            continue

        mapped_nodes = frozenset(node_map[node] for node in state.nodes)
        if not mapped_nodes.issubset(mapped_state.nodes):
            failures.append(
                MorphismFailure(
                    kind="node_map_codomain",
                    state_index=i,
                    detail="mapped state is missing mapped source nodes",
                )
            )

        if not preserves_relations(state, mapped_state, node_map):
            failures.append(
                MorphismFailure(
                    kind="relation_preservation",
                    state_index=i,
                    detail="forward state map does not preserve declared relations",
                )
            )

    inverse_node_roundtrip: bool | None = None

    if inverse_node_map is not None:
        inverse_node_roundtrip = True

        missing_target_nodes = target_node_universe - set(inverse_node_map)
        if missing_target_nodes:
            inverse_node_roundtrip = False
            failures.append(
                MorphismFailure(
                    kind="inverse_node_map_totality",
                    detail=f"{len(missing_target_nodes)} target nodes are unmapped",
                )
            )

        for node in source_node_universe:
            if node not in node_map:
                inverse_node_roundtrip = False
                continue
            mapped = node_map[node]
            if mapped not in inverse_node_map or inverse_node_map[mapped] != node:
                inverse_node_roundtrip = False
                failures.append(
                    MorphismFailure(
                        kind="inverse_node_source",
                        detail="inverse_node_map(node_map(x)) != x",
                    )
                )
                break

        for node in target_node_universe:
            if node not in inverse_node_map:
                inverse_node_roundtrip = False
                continue
            source_node = inverse_node_map[node]
            if source_node not in node_map or node_map[source_node] != node:
                inverse_node_roundtrip = False
                failures.append(
                    MorphismFailure(
                        kind="inverse_node_target",
                        detail="node_map(inverse_node_map(y)) != y",
                    )
                )
                break

        if inverse is not None:
            for j, state in enumerate(target):
                source_state = inverse(state)

                if not state.nodes.issubset(inverse_node_map.keys()):
                    failures.append(
                        MorphismFailure(
                            kind="inverse_node_map_totality",
                            state_index=j,
                            detail="target state contains unmapped nodes",
                        )
                    )
                    continue

                mapped_back_nodes = frozenset(
                    inverse_node_map[node]
                    for node in state.nodes
                )
                if not mapped_back_nodes.issubset(source_state.nodes):
                    failures.append(
                        MorphismFailure(
                            kind="inverse_node_map_codomain",
                            state_index=j,
                            detail="inverse state is missing reverse-mapped target nodes",
                        )
                    )

                if not preserves_relations(
                    state,
                    source_state,
                    inverse_node_map,
                ):
                    failures.append(
                        MorphismFailure(
                            kind="reverse_relation_preservation",
                            state_index=j,
                            detail="inverse state map does not preserve target relations",
                        )
                    )

    return FiniteRelationalMorphismReport(
        operator_report=operator_report,
        failures=tuple(failures),
        node_map_injective=node_map_injective,
        node_map_surjective=node_map_surjective,
        inverse_node_roundtrip=inverse_node_roundtrip,
    )
