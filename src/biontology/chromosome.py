from __future__ import annotations

from dataclasses import dataclass
from itertools import permutations
from typing import Callable, Iterable, Sequence

from .core import Operator, Relation, RelationalState, structural_signature

START = ("__START__", 1)
END = ("__END__", 1)


@dataclass(frozen=True, slots=True)
class Segment:
    identity: str
    orientation: int = 1

    def __post_init__(self) -> None:
        if not self.identity:
            raise ValueError("segment identity is required")
        if self.orientation not in (-1, 1):
            raise ValueError("segment orientation must be -1 or 1")


@dataclass(frozen=True, slots=True)
class Chromosome:
    segments: tuple[Segment, ...]

    def __post_init__(self) -> None:
        if not self.segments:
            raise ValueError("chromosome must contain at least one segment")
        ids = [s.identity for s in self.segments]
        if len(ids) != len(set(ids)):
            raise ValueError("segment identities must be unique in the reference domain")

    def duplicate(self, index: int, *, tag: str) -> "Chromosome":
        if not tag:
            raise ValueError("duplication tag is required")
        if index < 0 or index >= len(self.segments):
            raise IndexError("duplicate index out of range")
        src = self.segments[index]
        clone = Segment(f"{src.identity}__dup_{tag}", src.orientation)
        out = list(self.segments)
        out.insert(index + 1, clone)
        return Chromosome(tuple(out))

    def invert(self, start: int, stop: int) -> "Chromosome":
        if start < 0 or stop > len(self.segments) or stop - start < 2:
            raise IndexError("inversion must cover at least two valid segments")
        out = list(self.segments)
        block = [Segment(s.identity, -s.orientation) for s in reversed(out[start:stop])]
        out[start:stop] = block
        return Chromosome(tuple(out))

    def translocate(self, source: int, destination: int) -> "Chromosome":
        n = len(self.segments)
        if source < 0 or source >= n or destination < 0 or destination >= n:
            raise IndexError("translocation index out of range")
        if source == destination:
            raise ValueError("translocation must change position")
        out = list(self.segments)
        moved = out.pop(source)
        out.insert(destination, moved)
        return Chromosome(tuple(out))

    def recombine(
        self,
        donor: "Chromosome",
        *,
        left_cut: int,
        right_cut: int,
        tag: str,
    ) -> "Chromosome":
        if not tag:
            raise ValueError("recombination tag is required")
        if not 0 <= left_cut <= len(self.segments):
            raise IndexError("left_cut out of range")
        if not 0 <= right_cut <= len(donor.segments):
            raise IndexError("right_cut out of range")
        prefix = self.segments[:left_cut]
        suffix = tuple(
            Segment(f"{s.identity}__xo_{tag}", s.orientation)
            for s in donor.segments[right_cut:]
        )
        combined = prefix + suffix
        if not combined:
            raise ValueError("recombination cannot create an empty chromosome")
        return Chromosome(combined)


def encode_chromosome(chromosome: Chromosome, *, history: tuple[str, ...] = ()) -> RelationalState:
    segment_nodes = tuple((s.identity, s.orientation) for s in chromosome.segments)
    nodes = frozenset((START, END, *segment_nodes))
    chain = (START, *segment_nodes, END)
    relations = frozenset(
        Relation(chain[i], chain[i + 1], "next", 1)
        for i in range(len(chain) - 1)
    )
    return RelationalState(nodes, relations, history)


def decode_chromosome(state: RelationalState) -> Chromosome:
    next_edges = [r for r in state.relations if r.label == "next"]
    outgoing = {}
    incoming = {}
    for r in next_edges:
        if r.source in outgoing:
            raise ValueError("reference chromosome encoding requires unique next edge")
        if r.target in incoming:
            raise ValueError("reference chromosome encoding requires unique predecessor")
        outgoing[r.source] = r.target
        incoming[r.target] = r.source
    if START not in outgoing or END not in incoming:
        raise ValueError("missing chromosome anchors")
    cur = START
    visited = {START}
    segments: list[Segment] = []
    while cur != END:
        if cur not in outgoing:
            raise ValueError("broken chromosome chain")
        cur = outgoing[cur]
        if cur in visited:
            raise ValueError("cycle in chromosome chain")
        visited.add(cur)
        if cur != END:
            if not isinstance(cur, tuple) or len(cur) != 2:
                raise ValueError("invalid segment node")
            segments.append(Segment(str(cur[0]), int(cur[1])))
    if visited != set(state.nodes):
        raise ValueError("extra nodes outside chromosome chain")
    return Chromosome(tuple(segments))


ChromosomeTransform = Callable[[Chromosome], Chromosome]


def lift_chromosome_operator(name: str, transform: ChromosomeTransform) -> Operator:
    def lifted(state: RelationalState) -> RelationalState:
        chrom = decode_chromosome(state)
        out = transform(chrom)
        return encode_chromosome(out, history=state.history)
    return Operator(name, lifted)


def commuting_diagram_holds(
    chromosome: Chromosome,
    transform: ChromosomeTransform,
    lifted: Operator,
) -> bool:
    left = encode_chromosome(transform(chromosome))
    right = lifted(encode_chromosome(chromosome))
    return structural_signature(left) == structural_signature(right)


def unique_word_outcomes(
    chromosome: Chromosome,
    operators: Sequence[tuple[str, ChromosomeTransform]],
) -> set[tuple[Segment, ...]]:
    outcomes: set[tuple[Segment, ...]] = set()
    for word in permutations(operators):
        state = chromosome
        for _, transform in word:
            state = transform(state)
        outcomes.add(state.segments)
    return outcomes