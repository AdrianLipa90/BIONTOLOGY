from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Generic, Protocol, TypeVar, runtime_checkable

from .phase import PhaseObservation, RelationalPhaseLaw


S = TypeVar("S")


@runtime_checkable
class PhaseAdapter(Protocol[S]):
    """One-way domain adapter into the BIONTOLOGY relational phase core."""

    @property
    def name(self) -> str:
        ...

    def observe(self, state: S) -> PhaseObservation:
        ...


@dataclass(frozen=True, slots=True)
class FunctionalPhaseAdapter(Generic[S]):
    """Minimal adapter built from a fixed law and an integer displacement extractor."""

    name: str
    law: RelationalPhaseLaw
    displacement: Callable[[S], int]

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("adapter name is required")

    def observe(self, state: S) -> PhaseObservation:
        return self.law.observe(int(self.displacement(state)))


def observe_domain_state(adapter: PhaseAdapter[S], state: S) -> PhaseObservation:
    """Execute one typed, one-way domain-to-phase observation."""

    observation = adapter.observe(state)
    if not isinstance(observation, PhaseObservation):
        raise TypeError("phase adapter must return PhaseObservation")
    return observation
