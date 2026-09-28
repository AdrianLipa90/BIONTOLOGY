from .core import (
    Relation,
    RelationalState,
    Operator,
    apply_word,
    commute_on,
    has_path_memory,
    preserves_relations,
)
from .chromosome import Chromosome, Segment, encode_chromosome, decode_chromosome
from .phase import (
    Congruence,
    ModularPhase,
    OrbitTrace,
    PhaseChannel,
    PhaseObservation,
    PhaseRefinementTower,
    RelationalPhaseLaw,
    joint_hit_density,
    merge_congruences,
    merge_many_congruences,
    trace_finite_orbit,
)

__all__ = [
    "Relation",
    "RelationalState",
    "Operator",
    "apply_word",
    "commute_on",
    "has_path_memory",
    "preserves_relations",
    "Chromosome",
    "Segment",
    "encode_chromosome",
    "decode_chromosome",
    "Congruence",
    "ModularPhase",
    "OrbitTrace",
    "PhaseChannel",
    "PhaseObservation",
    "PhaseRefinementTower",
    "RelationalPhaseLaw",
    "joint_hit_density",
    "merge_congruences",
    "merge_many_congruences",
    "trace_finite_orbit",
]


from .adapters import FunctionalPhaseAdapter, PhaseAdapter, observe_domain_state

__all__ += [
    "FunctionalPhaseAdapter",
    "PhaseAdapter",
    "observe_domain_state",
]


from .control import (
    MatchedPhaseWordController,
    PhaseControlledResult,
    PhaseOrderBinding,
    PhaseRank,
    same_operator_multiset,
)

__all__ += [
    "MatchedPhaseWordController",
    "PhaseControlledResult",
    "PhaseOrderBinding",
    "PhaseRank",
    "same_operator_multiset",
]
