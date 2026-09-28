from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from math import cos, gcd, isfinite, lcm, pi, sin
from typing import Callable, Generic, Hashable, Iterable, Sequence, TypeVar


T = TypeVar("T", bound=Hashable)


@dataclass(frozen=True, slots=True, order=True)
class ModularPhase:
    """Exact phase represented as a residue class in Z / modulus Z."""

    residue: int
    modulus: int

    def __post_init__(self) -> None:
        if self.modulus <= 0:
            raise ValueError("phase modulus must be positive")
        object.__setattr__(self, "residue", self.residue % self.modulus)

    @property
    def fraction(self) -> Fraction:
        """Canonical rational phase in [0, 1)."""
        return Fraction(self.residue, self.modulus)

    @property
    def angle(self) -> float:
        """Angular representative in [0, 2*pi)."""
        return 2.0 * pi * self.residue / self.modulus

    @property
    def character(self) -> complex:
        """Unit-circle character exp(2*pi*i*residue/modulus)."""
        theta = self.angle
        return complex(cos(theta), sin(theta))

    def advance(self, delta: int) -> "ModularPhase":
        return ModularPhase(self.residue + int(delta), self.modulus)

    def equivalent(self, other: "ModularPhase") -> bool:
        """Equality as an element of Q/Z, allowing different moduli."""
        return self.fraction == other.fraction


@dataclass(frozen=True, slots=True)
class PhaseChannel:
    """One periodic observation channel for an integer-valued relation."""

    name: str
    modulus: int
    target: int = 0
    weight: Fraction | float | int = 1.0

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("phase channel name is required")
        if self.modulus <= 0:
            raise ValueError("phase channel modulus must be positive")
        if not isfinite(float(self.weight)):
            raise ValueError("phase channel weight must be finite")
        object.__setattr__(self, "target", self.target % self.modulus)

    def phase(self, displacement: int) -> ModularPhase:
        return ModularPhase(int(displacement), self.modulus)

    def is_hit(self, displacement: int) -> bool:
        return int(displacement) % self.modulus == self.target

    @property
    def target_phase(self) -> ModularPhase:
        return ModularPhase(self.target, self.modulus)


@dataclass(frozen=True, slots=True)
class PhaseObservation:
    """One exact observation of a displacement through a finite phase law."""

    displacement: int
    signature: tuple[ModularPhase, ...]
    hits: tuple[bool, ...]
    common_modulus: int

    def __post_init__(self) -> None:
        if self.common_modulus <= 0:
            raise ValueError("common_modulus must be positive")
        if len(self.signature) != len(self.hits):
            raise ValueError("signature and hit vector must have equal length")


@dataclass(frozen=True, slots=True)
class RelationalPhaseLaw:
    """Finite exact phase signature for an integer-valued relational displacement."""

    channels: tuple[PhaseChannel, ...]

    def __post_init__(self) -> None:
        names = [channel.name for channel in self.channels]
        if len(names) != len(set(names)):
            raise ValueError("phase channel names must be unique")

    @classmethod
    def from_moduli(
        cls,
        moduli: Iterable[int],
        *,
        prefix: str = "q",
    ) -> "RelationalPhaseLaw":
        channels = tuple(
            PhaseChannel(f"{prefix}{i}", int(modulus))
            for i, modulus in enumerate(moduli)
        )
        return cls(channels)

    def encode(self, displacement: int) -> tuple[ModularPhase, ...]:
        return tuple(channel.phase(displacement) for channel in self.channels)

    def hit_vector(self, displacement: int) -> tuple[bool, ...]:
        return tuple(channel.is_hit(displacement) for channel in self.channels)

    @property
    def refinement_tower(self) -> "PhaseRefinementTower":
        return PhaseRefinementTower(tuple(channel.modulus for channel in self.channels))

    @property
    def common_modulus(self) -> int:
        return self.refinement_tower.final_modulus

    def observe(self, displacement: int) -> PhaseObservation:
        displacement = int(displacement)
        return PhaseObservation(
            displacement=displacement,
            signature=self.encode(displacement),
            hits=self.hit_vector(displacement),
            common_modulus=self.common_modulus,
        )


    def retarget_time_origin(self, delta: int) -> "RelationalPhaseLaw":
        """Shift the declared time origin by delta ticks.

        A target a mod q becomes a-delta mod q.  Consequently, observation at
        tick r in the shifted law has exactly the same target-relative phase
        offsets as observation at tick r+delta in the original law.
        """
        delta = int(delta)
        return RelationalPhaseLaw(
            tuple(
                PhaseChannel(
                    name=channel.name,
                    modulus=channel.modulus,
                    target=channel.target - delta,
                    weight=channel.weight,
                )
                for channel in self.channels
            )
        )


@dataclass(frozen=True, slots=True)
class Congruence:
    residue: int
    modulus: int

    def __post_init__(self) -> None:
        if self.modulus <= 0:
            raise ValueError("congruence modulus must be positive")
        object.__setattr__(self, "residue", self.residue % self.modulus)

    @classmethod
    def from_phase(cls, phase: ModularPhase) -> "Congruence":
        return cls(phase.residue, phase.modulus)


def merge_congruences(left: Congruence, right: Congruence) -> Congruence | None:
    """Generalized CRT merge. Return None when the two classes are incompatible."""

    a, m = left.residue, left.modulus
    b, n = right.residue, right.modulus
    g = gcd(m, n)

    if (b - a) % g != 0:
        return None

    merged_modulus = lcm(m, n)
    m1 = m // g
    n1 = n // g

    if n1 == 1:
        step = 0
    else:
        step = (((b - a) // g) * pow(m1, -1, n1)) % n1

    return Congruence(a + m * step, merged_modulus)


def merge_many_congruences(
    congruences: Sequence[Congruence],
) -> Congruence | None:
    merged = Congruence(0, 1)
    for congruence in congruences:
        next_merged = merge_congruences(merged, congruence)
        if next_merged is None:
            return None
        merged = next_merged
    return merged


def joint_hit_density(channels: Sequence[PhaseChannel]) -> Fraction:
    """Uniform common-clock density of a simultaneous hit across finite channels."""

    merged = merge_many_congruences(
        tuple(Congruence(channel.target, channel.modulus) for channel in channels)
    )
    if merged is None:
        return Fraction(0, 1)
    return Fraction(1, merged.modulus)


@dataclass(frozen=True, slots=True)
class PhaseRefinementTower:
    """Nested finite common clocks generated by a sequence of channel periods."""

    periods: tuple[int, ...]

    def __post_init__(self) -> None:
        if any(period <= 0 for period in self.periods):
            raise ValueError("all refinement periods must be positive")

    @property
    def moduli(self) -> tuple[int, ...]:
        out: list[int] = []
        current = 1
        for period in self.periods:
            current = lcm(current, period)
            out.append(current)
        return tuple(out)

    @property
    def branching(self) -> tuple[int, ...]:
        out: list[int] = []
        previous = 1
        for current in self.moduli:
            out.append(current // previous)
            previous = current
        return tuple(out)

    @property
    def final_modulus(self) -> int:
        return self.moduli[-1] if self.periods else 1

    def add(self, period: int) -> "PhaseRefinementTower":
        return PhaseRefinementTower(self.periods + (int(period),))


@dataclass(frozen=True, slots=True)
class OrbitTrace(Generic[T]):
    """Exact eventually-periodic orbit decomposition."""

    prefix: tuple[T, ...]
    cycle: tuple[T, ...]

    @property
    def preperiod(self) -> int:
        return len(self.prefix)

    @property
    def period(self) -> int:
        return len(self.cycle)

    @property
    def states(self) -> tuple[T, ...]:
        return self.prefix + self.cycle


def trace_finite_orbit(
    seed: T,
    transition: Callable[[T], T],
    *,
    max_steps: int = 100_000,
) -> OrbitTrace[T]:
    """Trace a deterministic finite/eventually-periodic orbit until first repeat."""

    if max_steps <= 0:
        raise ValueError("max_steps must be positive")

    seen: dict[T, int] = {}
    states: list[T] = []
    current = seed

    for _ in range(max_steps):
        if current in seen:
            split = seen[current]
            return OrbitTrace(tuple(states[:split]), tuple(states[split:]))
        seen[current] = len(states)
        states.append(current)
        current = transition(current)

    raise RuntimeError("orbit did not repeat within max_steps")
