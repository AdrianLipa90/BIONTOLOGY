from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction

from .control import MatchedPhaseWordController


Permutation = tuple[int, ...]


@dataclass(frozen=True, slots=True)
class PhaseWordNode:
    permutation: Permutation
    operator_names: tuple[str, ...]
    count: int
    mass: Fraction


@dataclass(frozen=True, slots=True)
class PhaseWordEdge:
    source: Permutation
    target: Permutation
    count: int
    mass: Fraction


@dataclass(frozen=True, slots=True)
class PhaseWordGraph:
    """Exact operator-word orbit over one finite common phase clock."""

    common_modulus: int
    minimal_period: int
    permutations: tuple[Permutation, ...]
    nodes: tuple[PhaseWordNode, ...]
    edges: tuple[PhaseWordEdge, ...]

    @property
    def distinct_word_count(self) -> int:
        return len(self.nodes)

    @property
    def transition_count(self) -> int:
        return len(self.edges)

    @property
    def compression_ratio(self) -> Fraction:
        """Minimal word period divided by the full common phase modulus."""
        return Fraction(self.minimal_period, self.common_modulus)


def _minimal_period(sequence: tuple[Permutation, ...]) -> int:
    n = len(sequence)
    if n == 0:
        return 1
    for candidate in range(1, n + 1):
        if n % candidate:
            continue
        if all(sequence[i] == sequence[i % candidate] for i in range(n)):
            return candidate
    return n


def build_phase_word_graph(
    controller: MatchedPhaseWordController,
) -> PhaseWordGraph:
    """Enumerate the exact phase-selected operator-word graph over one common clock."""

    common_modulus = controller.law.common_modulus
    if common_modulus <= 0:
        raise ValueError("phase law common modulus must be positive")

    permutations = tuple(
        controller.ordered_indices(controller.law.observe(r))
        for r in range(common_modulus)
    )

    names = tuple(binding.operator.name for binding in controller.bindings)
    node_counts = Counter(permutations)

    nodes = tuple(
        PhaseWordNode(
            permutation=permutation,
            operator_names=tuple(names[i] for i in permutation),
            count=count,
            mass=Fraction(count, common_modulus),
        )
        for permutation, count in sorted(node_counts.items())
    )

    edge_counts = Counter(
        (
            permutations[r],
            permutations[(r + 1) % common_modulus],
        )
        for r in range(common_modulus)
    )

    edges = tuple(
        PhaseWordEdge(
            source=source,
            target=target,
            count=count,
            mass=Fraction(count, common_modulus),
        )
        for (source, target), count in sorted(edge_counts.items())
    )

    return PhaseWordGraph(
        common_modulus=common_modulus,
        minimal_period=_minimal_period(permutations),
        permutations=permutations,
        nodes=nodes,
        edges=edges,
    )
