from __future__ import annotations

from dataclasses import dataclass, replace
from typing import Callable, Hashable, Iterable, Mapping, Sequence

Node = Hashable


@dataclass(frozen=True, slots=True, order=True)
class Relation:
    source: Node
    target: Node
    label: str
    orientation: int = 1

    def __post_init__(self) -> None:
        if not self.label:
            raise ValueError("relation label is required")
        if self.orientation not in (-1, 0, 1):
            raise ValueError("orientation must be -1, 0, or 1")


@dataclass(frozen=True, slots=True)
class RelationalState:
    nodes: frozenset[Node]
    relations: frozenset[Relation]
    history: tuple[str, ...] = ()

    def __post_init__(self) -> None:
        for r in self.relations:
            if r.source not in self.nodes or r.target not in self.nodes:
                raise ValueError("relations must connect declared nodes")

    def append_history(self, operation: str) -> "RelationalState":
        if not operation:
            raise ValueError("operation name is required")
        return replace(self, history=self.history + (operation,))


@dataclass(frozen=True, slots=True)
class Operator:
    name: str
    transform: Callable[[RelationalState], RelationalState]

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("operator name is required")

    def __call__(self, state: RelationalState) -> RelationalState:
        out = self.transform(state)
        if not isinstance(out, RelationalState):
            raise TypeError("operator must return RelationalState")
        return out.append_history(self.name)


def apply_word(state: RelationalState, word: Sequence[Operator]) -> RelationalState:
    out = state
    for operator in word:
        out = operator(out)
    return out


def commute_on(state: RelationalState, left: Operator, right: Operator) -> bool:
    return apply_word(state, (left, right)) == apply_word(state, (right, left))


def structural_signature(state: RelationalState) -> tuple[frozenset[Node], frozenset[Relation]]:
    return state.nodes, state.relations


def has_path_memory(state: RelationalState, left: Operator, right: Operator) -> bool:
    a = apply_word(state, (left, right))
    b = apply_word(state, (right, left))
    return structural_signature(a) != structural_signature(b)


def preserves_relations(
    source: RelationalState,
    target: RelationalState,
    node_map: Mapping[Node, Node],
    *,
    labels: Iterable[str] | None = None,
) -> bool:
    selected = None if labels is None else frozenset(labels)
    target_rel = target.relations
    for r in source.relations:
        if selected is not None and r.label not in selected:
            continue
        if r.source not in node_map or r.target not in node_map:
            return False
        mapped = Relation(
            node_map[r.source],
            node_map[r.target],
            r.label,
            r.orientation,
        )
        if mapped not in target_rel:
            return False
    return True