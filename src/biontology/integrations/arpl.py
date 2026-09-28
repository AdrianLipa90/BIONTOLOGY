from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Sequence

from ..phase import (
    PhaseChannel,
    PhaseObservation,
    PhaseRefinementTower,
    RelationalPhaseLaw,
)


@dataclass(frozen=True, slots=True)
class ARPLChannelRecord:
    """Verified arithmetic phase-channel record exported by an external ARPL source."""

    prime: int
    period: int
    target_phase: int
    correction_ratio: Fraction = Fraction(1, 1)
    provenance: str = ""

    def __post_init__(self) -> None:
        if self.prime < 5:
            raise ValueError("ARPL prime label must be >= 5")
        if self.period <= 0:
            raise ValueError("ARPL period must be positive")
        if self.correction_ratio <= 0:
            raise ValueError("ARPL correction ratio must be positive")
        object.__setattr__(self, "target_phase", self.target_phase % self.period)


@dataclass(frozen=True, slots=True)
class ARPLPhaseBridge:
    """One-way record bridge from verified On-Primes/ARPL outputs into BIONTOLOGY."""

    h: int
    records: tuple[ARPLChannelRecord, ...]
    source_repo: str = "AdrianLipa90/On-Primes"
    source_ref: str = ""

    def __post_init__(self) -> None:
        if self.h <= 0:
            raise ValueError("ARPL base separation h must be positive")
        primes = [record.prime for record in self.records]
        if len(primes) != len(set(primes)):
            raise ValueError("ARPL records must use distinct prime labels")

    @classmethod
    def from_records(
        cls,
        h: int,
        records: Sequence[ARPLChannelRecord],
        *,
        source_repo: str = "AdrianLipa90/On-Primes",
        source_ref: str = "",
    ) -> "ARPLPhaseBridge":
        return cls(
            int(h),
            tuple(records),
            source_repo=source_repo,
            source_ref=source_ref,
        )

    @property
    def law(self) -> RelationalPhaseLaw:
        return RelationalPhaseLaw(
            tuple(
                PhaseChannel(
                    name=f"p{record.prime}",
                    modulus=record.period,
                    target=record.target_phase,
                    weight=record.correction_ratio,
                )
                for record in self.records
            )
        )

    @property
    def refinement_tower(self) -> PhaseRefinementTower:
        return PhaseRefinementTower(tuple(record.period for record in self.records))

    def observe_dyadic_time(self, r: int) -> PhaseObservation:
        r = int(r)
        if r < 0:
            raise ValueError("dyadic time r must be non-negative")
        return self.law.observe(r)

    def provenance_manifest(self) -> tuple[tuple[int, str], ...]:
        return tuple((record.prime, record.provenance) for record in self.records)
