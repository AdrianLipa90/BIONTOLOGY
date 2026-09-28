from dataclasses import dataclass

from biontology.adapters import FunctionalPhaseAdapter, observe_domain_state
from biontology.phase import ModularPhase, PhaseChannel, RelationalPhaseLaw


@dataclass(frozen=True)
class ToyState:
    left: int
    right: int


def test_functional_phase_adapter_is_one_way_and_typed():
    law = RelationalPhaseLaw(
        (
            PhaseChannel("mod4", 4, target=1),
            PhaseChannel("mod6", 6, target=5),
        )
    )
    adapter = FunctionalPhaseAdapter[
        ToyState
    ](
        name="toy-difference",
        law=law,
        displacement=lambda state: state.right - state.left,
    )

    observation = observe_domain_state(adapter, ToyState(10, 15))

    assert observation.displacement == 5
    assert observation.signature == (
        ModularPhase(1, 4),
        ModularPhase(5, 6),
    )
    assert observation.hits == (True, True)
    assert observation.common_modulus == 12
