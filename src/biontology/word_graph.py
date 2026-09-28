from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction

from .control import MatchedPhaseWordController
from .core import RelationalState, apply_word, structural_signature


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

    @property
    def word_support_ratio(self) -> Fraction:
        """Distinct selected words per common-clock phase state."""
        return Fraction(self.distinct_word_count, self.common_modulus)

    @property
    def node_collision_probability(self) -> Fraction:
        """Probability that two uniform phase ticks select the same word."""
        return sum((node.mass * node.mass for node in self.nodes), Fraction(0, 1))

    @property
    def effective_word_count(self) -> Fraction:
        """Inverse collision probability (Renyi-2 effective support size)."""
        collision = self.node_collision_probability
        return Fraction(1, 1) / collision


    def time_shift_offset_to(self, other: "PhaseWordGraph") -> int | None:
        """Return delta when other[r] == self[r+delta] on the full common clock."""
        if self.common_modulus != other.common_modulus:
            return None
        n = self.common_modulus
        if n == 0:
            return 0
        for delta in range(n):
            if all(
                other.permutations[r] == self.permutations[(r + delta) % n]
                for r in range(n)
            ):
                return delta
        return None


def _minimal_period(sequence: tuple[object, ...]) -> int:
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



@dataclass(frozen=True, slots=True)
class BehaviorClass:
    class_id: int
    permutations: tuple[Permutation, ...]
    count: int
    mass: Fraction


@dataclass(frozen=True, slots=True)
class BehaviorEdge:
    source_class: int
    target_class: int
    count: int
    mass: Fraction


@dataclass(frozen=True, slots=True)
class BehaviorQuotientGraph:
    """Finite-domain quotient of a phase word graph by structural behavior."""

    word_graph: PhaseWordGraph
    validation_state_count: int
    classes: tuple[BehaviorClass, ...]
    edges: tuple[BehaviorEdge, ...]
    tick_classes: tuple[int, ...]
    behavioral_period: int

    @property
    def class_count(self) -> int:
        return len(self.classes)

    @property
    def behavioral_compression_ratio(self) -> Fraction:
        return Fraction(self.class_count, self.word_graph.distinct_word_count)

    @property
    def class_collision_probability(self) -> Fraction:
        """Probability that two uniform phase ticks are behaviorally equivalent."""
        return sum((cls.mass * cls.mass for cls in self.classes), Fraction(0, 1))

    @property
    def effective_behavior_count(self) -> Fraction:
        collision = self.class_collision_probability
        return Fraction(1, 1) / collision

    @property
    def path_memory_witness(self) -> bool:
        """Whether the supplied validation domain distinguishes at least two behaviors."""
        return self.class_count > 1

    @property
    def behavioral_clock_compression_ratio(self) -> Fraction:
        return Fraction(self.behavioral_period, self.word_graph.common_modulus)

    def behavior_class_at_tick(self, r: int) -> int:
        if not self.tick_classes:
            raise ValueError("behavior quotient has no phase ticks")
        return self.tick_classes[int(r) % len(self.tick_classes)]


def quotient_phase_word_graph_by_behavior(
    controller: MatchedPhaseWordController,
    validation_states: tuple[RelationalState, ...],
) -> BehaviorQuotientGraph:
    """Identify phase-selected words that act identically on all supplied states."""

    if not validation_states:
        raise ValueError("at least one validation state is required")

    graph = build_phase_word_graph(controller)
    signature_to_class: dict[object, int] = {}
    class_members: dict[int, list[Permutation]] = {}
    permutation_to_class: dict[Permutation, int] = {}

    for node in graph.nodes:
        word = tuple(controller.bindings[i].operator for i in node.permutation)
        behavior_signature = tuple(
            structural_signature(apply_word(state, word))
            for state in validation_states
        )
        class_id = signature_to_class.get(behavior_signature)
        if class_id is None:
            class_id = len(signature_to_class)
            signature_to_class[behavior_signature] = class_id
            class_members[class_id] = []
        class_members[class_id].append(node.permutation)
        permutation_to_class[node.permutation] = class_id

    node_count_by_permutation = {
        node.permutation: node.count
        for node in graph.nodes
    }

    classes = tuple(
        BehaviorClass(
            class_id=class_id,
            permutations=tuple(class_members[class_id]),
            count=sum(
                node_count_by_permutation[permutation]
                for permutation in class_members[class_id]
            ),
            mass=Fraction(
                sum(
                    node_count_by_permutation[permutation]
                    for permutation in class_members[class_id]
                ),
                graph.common_modulus,
            ),
        )
        for class_id in sorted(class_members)
    )

    edge_counts: Counter[tuple[int, int]] = Counter()
    for edge in graph.edges:
        edge_counts[
            (
                permutation_to_class[edge.source],
                permutation_to_class[edge.target],
            )
        ] += edge.count

    edges = tuple(
        BehaviorEdge(
            source_class=source,
            target_class=target,
            count=count,
            mass=Fraction(count, graph.common_modulus),
        )
        for (source, target), count in sorted(edge_counts.items())
    )

    tick_classes = tuple(
        permutation_to_class[permutation]
        for permutation in graph.permutations
    )

    return BehaviorQuotientGraph(
        word_graph=graph,
        validation_state_count=len(validation_states),
        classes=classes,
        edges=edges,
        tick_classes=tick_classes,
        behavioral_period=_minimal_period(tuple(tick_classes)),
    )
