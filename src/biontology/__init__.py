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
    MatchedOrderComparison,
    MatchedPhaseWordController,
    PhaseControlledResult,
    PhaseOrderBinding,
    PhaseRank,
    compare_matched_orders,
    same_operator_multiset,
)

__all__ += [
    "MatchedOrderComparison",
    "MatchedPhaseWordController",
    "PhaseControlledResult",
    "PhaseOrderBinding",
    "PhaseRank",
    "compare_matched_orders",
    "same_operator_multiset",
]


from .integrations.arpl import ARPLCaseValidationReport, ARPLChannelRecord, ARPLPhaseBridge, ARPL_RECORD_SCHEMA, validate_exported_arpl_case

__all__ += [
    "ARPLCaseValidationReport",
    "ARPLChannelRecord",
    "ARPL_RECORD_SCHEMA",
    "ARPLPhaseBridge",
    "validate_exported_arpl_case",
]


from .experiments import (
    MatchedPermutationExperiment,
    MatchedPermutationOutcome,
    run_matched_permutation_experiment,
)

__all__ += [
    "MatchedPermutationExperiment",
    "MatchedPermutationOutcome",
    "run_matched_permutation_experiment",
]


from .chromosome_phase import (
    ChromosomeOrderComparison,
    ChromosomePhaseBinding,
    ChromosomePhaseRun,
    build_chromosome_phase_controller,
    compare_chromosome_phase_to_control,
    run_chromosome_matched_permutation_experiment,
    run_chromosome_phase,
)

__all__ += [
    "ChromosomeOrderComparison",
    "ChromosomePhaseBinding",
    "ChromosomePhaseRun",
    "build_chromosome_phase_controller",
    "compare_chromosome_phase_to_control",
    "run_chromosome_matched_permutation_experiment",
    "run_chromosome_phase",
]


from .braid import (
    BraidRepresentationReport,
    BraidValidationReport,
    InverseRelationResult,
    OperatorRelationResult,
    PhaseBraidWordReport,
    check_braid_relation,
    check_commutation_relation,
    check_inverse_pair,
    validate_braid_relations,
    validate_braid_representation,
    validate_phase_braid_word_graph,
)

__all__ += [
    "BraidRepresentationReport",
    "BraidValidationReport",
    "InverseRelationResult",
    "OperatorRelationResult",
    "PhaseBraidWordReport",
    "check_braid_relation",
    "check_commutation_relation",
    "check_inverse_pair",
    "validate_braid_relations",
    "validate_braid_representation",
    "validate_phase_braid_word_graph",
]


from .word_graph import (
    BehaviorClass,
    BehaviorEdge,
    BehaviorQuotientGraph,
    PhaseWordEdge,
    PhaseWordGraph,
    PhaseWordNode,
    build_phase_word_graph,
    quotient_phase_word_graph_by_behavior,
)

__all__ += [
    "BehaviorClass",
    "BehaviorEdge",
    "BehaviorQuotientGraph",
    "PhaseWordEdge",
    "PhaseWordGraph",
    "PhaseWordNode",
    "build_phase_word_graph",
    "quotient_phase_word_graph_by_behavior",
]


from .morphism import (
    FiniteOperatorMorphismReport,
    FiniteRelationalMorphismReport,
    MorphismFailure,
    NamedTransition,
    validate_finite_operator_morphism,
    validate_finite_relational_morphism,
)

__all__ += [
    "FiniteOperatorMorphismReport",
    "FiniteRelationalMorphismReport",
    "MorphismFailure",
    "NamedTransition",
    "validate_finite_operator_morphism",
    "validate_finite_relational_morphism",
]


from .cymatics import (
    CouplingEnergyPhaseProfile,
    CouplingResidualPhaseProfile,
    ExactHarmonicSupport,
    GramHarmonicTransferReport,
    InvariantSectorHarmonicDecomposition,
    LaggedCrossResponseProfile,
    MultiLagOrientationSpectrum,
    ResidualRelationalGramProfile,
    CymaticResponseTensor,
    ParityCoupledFourierBlock,
    FractalOrbitalCymaticOperator,
    PhaseOperatorCouplingReport,
    PhaseOperatorPeriodHierarchy,
    build_fractal_orbital_cymatic_operator,
    build_parity_coupled_fourier_block,
    build_phase_operator_period_hierarchy,
    combined_periodic_fourier_cosets,
    combined_periodic_selector_activation_level,
    combined_periodic_selector_period,
    commutator_residual,
    coupling_energy_phase_profile,
    coupling_residual_phase_profile,
    cyclic_support_sumset,
    exact_invariant_sector_harmonic_decomposition,
    exact_invariant_sector_harmonic_support,
    exact_matrix_harmonic_support,
    gram_harmonic_transfer_report,
    lagged_cross_response_profile,
    left_transform_residual_profile,
    multi_lag_orientation_spectrum,
    residual_relational_gram_profile,
    cyclic_laplacian_eigenvalue,
    cymatic_response_tensor,
    fixed_word_transition_matrix,
    identity_matrix,
    joint_phase_operator_transition_matrix,
    kronecker_product,
    matrix_add,
    matrix_multiply,
    matrix_scale,
    matrix_subtract,
    matrix_vector,
    normalized_residual,
    operator_response_tensor,
    orbital_closure_residual,
    phase_coherence_scalar,
    phase_operator_coupling_report,
    phase_shift_matrix,
    phase_translation_matrix,
    parity_fourier_pair,
    parity_refinement_is_compatible,
    parity_refinement_commutator_frobenius_squared,
    parity_projector_fourier_block,
    periodic_fourier_cosets,
    periodic_mask_preserves_refinement_origin_partition,
    periodic_mask_refinement_activation_level,
    periodic_mask_refinement_is_compatible,
    quadratic_form,
    refinement_character_is_inherited,
    refinement_character_origin,
    refinement_defect,
    refinement_detail,
    refinement_detail_matrix,
    refinement_laplacian,
    refinement_projection,
    refinement_projection_matrix,
    refinement_pullback,
    refinement_pullback_matrix,
    refinement_strain_tensor,
    squared_norm,
    transport_laplacian,
    three_state_permutation_irrep_projectors,
    transpose,
)

__all__ += [
    "CouplingEnergyPhaseProfile",
    "CouplingResidualPhaseProfile",
    "ExactHarmonicSupport",
    "GramHarmonicTransferReport",
    "InvariantSectorHarmonicDecomposition",
    "LaggedCrossResponseProfile",
    "MultiLagOrientationSpectrum",
    "ResidualRelationalGramProfile",
    "CymaticResponseTensor",
    "ParityCoupledFourierBlock",
    "FractalOrbitalCymaticOperator",
    "PhaseOperatorCouplingReport",
    "PhaseOperatorPeriodHierarchy",
    "build_fractal_orbital_cymatic_operator",
    "build_parity_coupled_fourier_block",
    "build_phase_operator_period_hierarchy",
    "combined_periodic_fourier_cosets",
    "combined_periodic_selector_activation_level",
    "combined_periodic_selector_period",
    "commutator_residual",
    "coupling_energy_phase_profile",
    "coupling_residual_phase_profile",
    "cyclic_support_sumset",
    "exact_invariant_sector_harmonic_decomposition",
    "exact_invariant_sector_harmonic_support",
    "exact_matrix_harmonic_support",
    "gram_harmonic_transfer_report",
    "lagged_cross_response_profile",
    "left_transform_residual_profile",
    "multi_lag_orientation_spectrum",
    "residual_relational_gram_profile",
    "cyclic_laplacian_eigenvalue",
    "cymatic_response_tensor",
    "fixed_word_transition_matrix",
    "identity_matrix",
    "joint_phase_operator_transition_matrix",
    "kronecker_product",
    "matrix_add",
    "matrix_multiply",
    "matrix_scale",
    "matrix_subtract",
    "matrix_vector",
    "normalized_residual",
    "operator_response_tensor",
    "orbital_closure_residual",
    "phase_coherence_scalar",
    "phase_operator_coupling_report",
    "phase_shift_matrix",
    "phase_translation_matrix",
    "parity_fourier_pair",
    "parity_refinement_is_compatible",
    "parity_refinement_commutator_frobenius_squared",
    "parity_projector_fourier_block",
    "periodic_fourier_cosets",
    "periodic_mask_preserves_refinement_origin_partition",
    "periodic_mask_refinement_activation_level",
    "periodic_mask_refinement_is_compatible",
    "quadratic_form",
    "refinement_character_is_inherited",
    "refinement_character_origin",
    "refinement_defect",
    "refinement_detail",
    "refinement_detail_matrix",
    "refinement_laplacian",
    "refinement_projection",
    "refinement_projection_matrix",
    "refinement_pullback",
    "refinement_pullback_matrix",
    "refinement_strain_tensor",
    "squared_norm",
    "transport_laplacian",
    "three_state_permutation_irrep_projectors",
    "transpose",
]
