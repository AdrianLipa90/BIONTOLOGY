from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Mapping, Sequence

ARPL_RECORD_SCHEMA = "biontology.arpl-channel-record/v1"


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
        if not isinstance(self.correction_ratio, Fraction):
            object.__setattr__(self, "correction_ratio", Fraction(self.correction_ratio))
        if self.prime < 5:
            raise ValueError("ARPL prime label must be >= 5")
        if self.period <= 0:
            raise ValueError("ARPL period must be positive")
        if self.correction_ratio <= 0:
            raise ValueError("ARPL correction ratio must be positive")
        object.__setattr__(self, "target_phase", self.target_phase % self.period)

    @classmethod
    def from_exported_record(cls, record: Mapping[str, object]) -> "ARPLChannelRecord":
        schema = record.get("schema")
        if schema != ARPL_RECORD_SCHEMA:
            raise ValueError("unsupported ARPL bridge schema")
        try:
            prime = int(record["prime"])
            period = int(record["period"])
            target_phase = int(record["target_phase"])
            numerator = int(record["correction_numerator"])
            denominator = int(record["correction_denominator"])
            provenance = str(record["provenance"])
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError("malformed ARPL bridge record") from exc
        if numerator <= 0:
            raise ValueError("ARPL correction numerator must be positive")
        if denominator <= 0:
            raise ValueError("ARPL correction denominator must be positive")
        if not provenance:
            raise ValueError("ARPL provenance is required")
        if period <= 0:
            raise ValueError("ARPL period must be positive")
        if not 0 <= target_phase < period:
            raise ValueError("exported ARPL target phase must already be canonical")
        return cls(
            prime=prime,
            period=period,
            target_phase=target_phase,
            correction_ratio=Fraction(numerator, denominator),
            provenance=provenance,
        )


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

    @classmethod
    def from_exported_records(
        cls,
        h: int,
        records: Sequence[Mapping[str, object]],
        *,
        source_repo: str = "AdrianLipa90/On-Primes",
        source_ref: str = "",
    ) -> "ARPLPhaseBridge":
        parsed = tuple(ARPLChannelRecord.from_exported_record(record) for record in records)
        return cls.from_records(
            h,
            parsed,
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



@dataclass(frozen=True, slots=True)
class ARPLCaseValidationReport:
    h: int
    record_count: int
    failures: tuple[str, ...]

    @property
    def passed(self) -> bool:
        return not self.failures


def validate_exported_arpl_case(
    case: Mapping[str, object],
    *,
    source_ref: str = "",
) -> ARPLCaseValidationReport:
    """Validate one self-checking On-Primes ARPL case inside BIONTOLOGY."""
    failures: list[str] = []

    try:
        h = int(case["h"])
        records_obj = case["records"]
        if not isinstance(records_obj, Sequence) or isinstance(records_obj, (str, bytes)):
            raise TypeError("records must be a sequence")
        records = tuple(records_obj)
        bridge = ARPLPhaseBridge.from_exported_records(
            h,
            records,
            source_ref=source_ref,
        )
    except (KeyError, TypeError, ValueError) as exc:
        raw_h = case.get("h", 0)
        try:
            reported_h = int(raw_h or 0)
        except (TypeError, ValueError):
            reported_h = 0
        return ARPLCaseValidationReport(
            h=reported_h,
            record_count=0,
            failures=(f"malformed case: {exc}",),
        )

    expected_primes = case.get("primes")
    if expected_primes is not None:
        try:
            primes = tuple(int(p) for p in expected_primes)  # type: ignore[arg-type]
        except (TypeError, ValueError):
            failures.append("primes field is malformed")
        else:
            actual = tuple(record.prime for record in bridge.records)
            if actual != primes:
                failures.append(f"prime sequence mismatch: {actual!r} != {primes!r}")

    expected_moduli = case.get("moduli")
    if expected_moduli is not None:
        try:
            moduli = tuple(int(x) for x in expected_moduli)  # type: ignore[arg-type]
        except (TypeError, ValueError):
            failures.append("moduli field is malformed")
        else:
            if bridge.refinement_tower.moduli != moduli:
                failures.append(
                    f"refinement moduli mismatch: {bridge.refinement_tower.moduli!r} != {moduli!r}"
                )

    expected_branching = case.get("branching")
    if expected_branching is not None:
        try:
            branching = tuple(int(x) for x in expected_branching)  # type: ignore[arg-type]
        except (TypeError, ValueError):
            failures.append("branching field is malformed")
        else:
            if bridge.refinement_tower.branching != branching:
                failures.append(
                    f"refinement branching mismatch: {bridge.refinement_tower.branching!r} != {branching!r}"
                )

    probes = case.get("probes", {})
    if not isinstance(probes, Mapping):
        failures.append("probes field is malformed")
    else:
        for r_text, expected_hits in probes.items():
            try:
                r = int(r_text)
            except (TypeError, ValueError):
                failures.append(f"malformed probe time {r_text!r}")
                continue
            if (
                not isinstance(expected_hits, Sequence)
                or isinstance(expected_hits, (str, bytes))
                or not all(isinstance(x, bool) for x in expected_hits)
            ):
                failures.append(f"malformed probe hits at r={r}")
                continue
            expected = tuple(expected_hits)
            actual = bridge.observe_dyadic_time(r).hits
            if actual != expected:
                failures.append(f"probe mismatch at r={r}: {actual!r} != {expected!r}")

    return ARPLCaseValidationReport(
        h=h,
        record_count=len(bridge.records),
        failures=tuple(failures),
    )
