from fractions import Fraction
from itertools import product
from math import cos, pi, sin

from biontology.control import (
    MatchedPhaseWordController,
    PhaseOrderBinding,
)
from biontology.core import Operator, RelationalState
from biontology.cymatics import (
    CouplingResidualPhaseProfile,
    PhaseOperatorPeriodHierarchy,
    build_fractal_orbital_cymatic_operator,
    build_parity_coupled_fourier_block,
    build_phase_operator_period_hierarchy,
    combined_periodic_fourier_cosets,
    combined_periodic_selector_period,
    commutator_residual,
    coupling_energy_phase_profile,
    coupling_residual_phase_profile,
    cyclic_support_sumset,
    cymatic_response_tensor,
    exact_invariant_sector_harmonic_decomposition,
    exact_invariant_sector_harmonic_support,
    exact_matrix_harmonic_support,
    gram_harmonic_transfer_report,
    lagged_cross_response_profile,
    left_transform_residual_profile,
    fixed_word_transition_matrix,
    identity_matrix,
    joint_phase_operator_transition_matrix,
    kronecker_product,
    matrix_multiply,
    matrix_vector,
    multi_lag_orientation_spectrum,
    operator_response_tensor,
    orbital_closure_residual,
    phase_coherence_scalar,
    phase_operator_coupling_report,
    phase_shift_matrix,
    phase_translation_matrix,
    parity_fourier_pair,
    parity_refinement_is_compatible,
    parity_refinement_commutator_frobenius_squared,
    periodic_fourier_cosets,
    periodic_mask_preserves_refinement_origin_partition,
    periodic_mask_refinement_activation_level,
    periodic_mask_refinement_is_compatible,
    quadratic_form,
    reference_free_behavior_quotient,
    refinement_character_origin,
    refinement_defect,
    refinement_detail,
    refinement_detail_matrix,
    refinement_projection,
    refinement_projection_matrix,
    refinement_pullback,
    refinement_pullback_matrix,
    refinement_strain_tensor,
    residual_relational_gram_profile,
    residual_centered_geometry_profile,
    residual_information_hierarchy_report,
    residual_phase_distance_profile,
    residual_phase_kernel_profile,
    three_state_permutation_irrep_projectors,
    transport_laplacian,
    transpose,
)
from biontology.phase import PhaseChannel, RelationalPhaseLaw
from biontology.word_graph import (
    build_phase_word_graph,
    quotient_phase_word_graph_by_behavior,
)


def state(index: int) -> RelationalState:
    return RelationalState(
        frozenset({index}),
        frozenset(),
    )


def permutation_operator(
    name: str,
    mapping: dict[int, int],
) -> Operator:
    def transform(current: RelationalState) -> RelationalState:
        index = next(iter(current.nodes))
        return state(mapping[index])

    return Operator(name, transform)


def test_refinement_pullback_projection_roundtrip_is_exact():
    coarse = (
        Fraction(1, 3),
        Fraction(2, 5),
    )

    fine = refinement_pullback(
        coarse,
        fine_modulus=6,
    )

    assert fine == coarse * 3
    assert refinement_projection(
        fine,
        coarse_modulus=2,
    ) == coarse
    assert refinement_detail(
        fine,
        coarse_modulus=2,
    ) == (Fraction(0),) * 6
    assert refinement_defect(
        fine,
        coarse_modulus=2,
    ) == 0.0


def test_phase_coherence_is_one_at_joint_target():
    law = RelationalPhaseLaw(
        (
            PhaseChannel("a", 4, target=1, weight=2),
            PhaseChannel("b", 6, target=3, weight=3),
        )
    )

    observation = law.observe(9)

    assert abs(
        phase_coherence_scalar(law, observation)
        - 1.0
    ) < 1.0e-15


def test_phase_operator_coupling_is_zero_for_phase_independent_effect():
    identity = Operator("I", lambda current: current)
    law = RelationalPhaseLaw(
        (
            PhaseChannel("q2", 2, target=0),
            PhaseChannel("q3", 3, target=1),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(identity, 0),
            PhaseOrderBinding(identity, 1),
        ),
    )

    report = phase_operator_coupling_report(
        controller,
        (state(0),),
    )

    assert report.separable
    assert report.coupled_transition_fraction == 0
    assert report.frobenius_squared == 0


def test_phase_operator_coupling_detects_noncommuting_order_effect():
    left = permutation_operator(
        "A",
        {0: 1, 1: 0, 2: 2},
    )
    right = permutation_operator(
        "B",
        {0: 0, 1: 2, 2: 1},
    )
    law = RelationalPhaseLaw(
        (
            PhaseChannel("q2", 2, target=0),
            PhaseChannel("q3", 3, target=0),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(left, 0),
            PhaseOrderBinding(right, 1),
        ),
    )

    report = phase_operator_coupling_report(
        controller,
        (state(0), state(1), state(2)),
    )

    assert not report.separable
    assert report.frobenius_squared > 0
    assert report.coupled_transition_fraction > 0
    assert report.coupled_transition_fraction <= 1


def test_transport_laplacian_is_symmetric_and_psd_on_probes():
    laplacian = transport_laplacian(
        phase_shift_matrix(5)
    )

    assert laplacian == transpose(laplacian)

    for probe in (
        (1, 0, 0, 0, 0),
        (1, -1, 2, 0, 3),
        (1, 1, 1, 1, 1),
    ):
        assert quadratic_form(
            laplacian,
            probe,
        ) >= 0


def test_cymatic_response_tensor_has_hermitian_split():
    tensor = cymatic_response_tensor(
        (
            (1, 1j),
            (1j, 1),
        ),
        weights=(1, 2),
    )

    dimension = len(tensor.hermitian)
    for i in range(dimension):
        for j in range(dimension):
            assert abs(
                tensor.hermitian[i][j]
                - tensor.hermitian[j][i].conjugate()
            ) < 1.0e-15
            assert abs(
                tensor.directional[i][j]
                - tensor.directional[j][i]
            ) < 1.0e-15
            assert abs(
                tensor.orientation[i][j]
                + tensor.orientation[j][i]
            ) < 1.0e-15

    assert all(
        abs(tensor.orientation[i][i]) < 1.0e-15
        for i in range(dimension)
    )


def test_negative_response_weight_fails_closed():
    try:
        cymatic_response_tensor(
            (
                (1, 2),
                (3, 4),
            ),
            weights=(1, -1),
        )
    except ValueError as exc:
        assert "non-negative" in str(exc)
    else:
        raise AssertionError(
            "negative response weights must fail closed"
        )


def test_orbital_and_commutator_residuals_separate_controls():
    identity = (
        (1, 0),
        (0, 1),
    )
    sigma_x = (
        (0, 1),
        (1, 0),
    )
    sigma_z = (
        (1, 0),
        (0, -1),
    )
    psi = (1, 0)

    assert orbital_closure_residual(
        identity,
        psi,
    ) == 0.0
    assert orbital_closure_residual(
        sigma_x,
        psi,
    ) > 0.0
    assert commutator_residual(
        sigma_x,
        identity,
        psi,
    ) == 0.0
    assert commutator_residual(
        sigma_x,
        sigma_z,
        psi,
    ) > 0.0


def test_operator_response_tensor_and_refinement_strain():
    identity = (
        (1, 0),
        (0, 1),
    )
    sigma_x = (
        (0, 1),
        (1, 0),
    )

    tensor = operator_response_tensor(
        (identity, sigma_x),
        (1, 0),
    )

    assert tensor.directional[0][0] == 0.0
    assert tensor.directional[1][1] > 0.0

    strain = refinement_strain_tensor(
        (
            (2, 1),
            (1, 3),
        ),
        (
            (1, 1),
            (1, 1),
        ),
    )

    assert strain == (
        (1, 0),
        (0, 2),
    )


def test_non_divisible_refinement_fails_closed():
    try:
        refinement_pullback(
            (1, 2),
            fine_modulus=5,
        )
    except ValueError as exc:
        assert "integer refinement" in str(exc)
    else:
        raise AssertionError(
            "non-divisible refinement must fail closed"
        )


def test_refinement_matrices_form_exact_projection_pair():
    pullback = refinement_pullback_matrix(2, 6)
    projection = refinement_projection_matrix(2, 6)

    assert matrix_multiply(
        projection,
        pullback,
    ) == identity_matrix(2)

    detail = refinement_detail_matrix(2, 6)

    assert matrix_multiply(
        detail,
        pullback,
    ) == (
        (0, 0),
        (0, 0),
        (0, 0),
        (0, 0),
        (0, 0),
        (0, 0),
    )
    assert matrix_multiply(
        detail,
        detail,
    ) == detail


def test_fractal_orbital_cymatic_operator_is_symmetric_psd_on_fixture():
    left = permutation_operator(
        "A",
        {0: 1, 1: 0, 2: 2},
    )
    right = permutation_operator(
        "B",
        {0: 0, 1: 2, 2: 1},
    )
    law = RelationalPhaseLaw(
        (
            PhaseChannel("q2", 2, target=0),
            PhaseChannel("q3", 3, target=0),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(left, 0),
            PhaseOrderBinding(right, 1),
        ),
    )

    operator = build_fractal_orbital_cymatic_operator(
        controller,
        (state(0), state(1), state(2)),
        coarse_modulus=2,
        alpha=1,
        beta=1,
        gamma=1,
        eta=1,
    )

    assert operator.matrix == transpose(
        operator.matrix
    )

    dimension = len(operator.matrix)
    probes = [
        tuple(
            1 if i == basis_index else 0
            for i in range(dimension)
        )
        for basis_index in range(
            min(8, dimension)
        )
    ]
    probes.append(
        tuple(
            (i % 5) - 2
            for i in range(dimension)
        )
    )

    for probe in probes:
        assert quadratic_form(
            operator.matrix,
            probe,
        ) >= -1.0e-12


def test_fractal_orbital_cymatic_operator_requires_scale_for_gamma():
    identity = Operator(
        "I",
        lambda current: current,
    )
    law = RelationalPhaseLaw(
        (
            PhaseChannel(
                "q2",
                2,
                target=0,
            ),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(
                identity,
                0,
            ),
        ),
    )

    try:
        build_fractal_orbital_cymatic_operator(
            controller,
            (state(0),),
            gamma=1.0,
        )
    except ValueError as exc:
        assert "coarse_modulus" in str(exc)
    else:
        raise AssertionError(
            "non-zero scale weight without scale "
            "must fail closed"
        )


def test_fractal_orbital_cymatic_operator_rejects_negative_coefficients():
    identity = Operator(
        "I",
        lambda current: current,
    )
    law = RelationalPhaseLaw(
        (
            PhaseChannel(
                "q2",
                2,
                target=0,
            ),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(
                identity,
                0,
            ),
        ),
    )

    try:
        build_fractal_orbital_cymatic_operator(
            controller,
            (state(0),),
            eta=-1.0,
        )
    except ValueError as exc:
        assert "non-negative" in str(exc)
    else:
        raise AssertionError(
            "negative coefficient must fail closed"
        )


def test_arpl30_phase_laplacian_intertwines_refinement_tower_exactly():
    u26 = refinement_pullback_matrix(2, 6)
    u630 = refinement_pullback_matrix(6, 30)

    delta2 = transport_laplacian(phase_shift_matrix(2))
    delta6 = transport_laplacian(phase_shift_matrix(6))
    delta30 = transport_laplacian(phase_shift_matrix(30))

    assert matrix_multiply(delta6, u26) == matrix_multiply(u26, delta2)
    assert matrix_multiply(delta30, u630) == matrix_multiply(u630, delta6)


def test_arpl30_parity_mode_survives_2_6_30_refinement_exactly():
    parity2 = (1, -1)
    u26 = refinement_pullback_matrix(2, 6)
    u630 = refinement_pullback_matrix(6, 30)

    parity6 = matrix_vector(u26, parity2)
    parity30 = matrix_vector(u630, parity6)

    delta2 = transport_laplacian(phase_shift_matrix(2))
    delta6 = transport_laplacian(phase_shift_matrix(6))
    delta30 = transport_laplacian(phase_shift_matrix(30))

    assert matrix_vector(delta2, parity2) == tuple(4 * value for value in parity2)
    assert matrix_vector(delta6, parity6) == tuple(4 * value for value in parity6)
    assert matrix_vector(delta30, parity30) == tuple(4 * value for value in parity30)

    assert refinement_detail(parity6, coarse_modulus=2) == (0,) * 6
    assert refinement_detail(parity30, coarse_modulus=6) == (0,) * 30


def test_arpl30_identity_action_is_exact_zero_coupling():
    identity = Operator("I", lambda current: current)
    law = RelationalPhaseLaw(
        (
            PhaseChannel("p5", 2, target=1, weight=Fraction(2, 1)),
            PhaseChannel("p7", 3, target=1, weight=Fraction(4, 3)),
            PhaseChannel("p11", 5, target=2, weight=Fraction(8, 7)),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(identity, 0),
            PhaseOrderBinding(identity, 1),
            PhaseOrderBinding(identity, 2),
        ),
    )

    report = phase_operator_coupling_report(controller, (state(0),))

    assert report.frobenius_squared == 0
    assert report.coupled_transition_fraction == 0


def test_arpl30_synthetic_noncommuting_carrier_has_exact_half_coupling():
    identity = Operator("I", lambda current: current)
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    law = RelationalPhaseLaw(
        (
            PhaseChannel("p5", 2, target=1, weight=Fraction(2, 1)),
            PhaseChannel("p7", 3, target=1, weight=Fraction(4, 3)),
            PhaseChannel("p11", 5, target=2, weight=Fraction(8, 7)),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(left, 0),
            PhaseOrderBinding(right, 1),
            PhaseOrderBinding(identity, 2),
        ),
    )

    report = phase_operator_coupling_report(
        controller,
        (state(0), state(1), state(2)),
    )

    assert report.frobenius_squared == 90
    assert report.coupled_transition_fraction == Fraction(1, 2)

    coupling_energy = matrix_multiply(
        transpose(report.residual),
        report.residual,
    )
    state_standard_projector_times_three = (
        (2, -1, -1),
        (-1, 2, -1),
        (-1, -1, 2),
    )
    odd_target_projector = tuple(
        tuple(
            1 if i == j and i % 2 == 1 else 0
            for j in range(30)
        )
        for i in range(30)
    )

    assert coupling_energy == kronecker_product(
        state_standard_projector_times_three,
        odd_target_projector,
    )

    b_before_a_ticks = tuple(
        tick
        for tick in range(30)
        if controller.ordered_indices(law.observe(tick)).index(1)
        < controller.ordered_indices(law.observe(tick)).index(0)
    )
    assert b_before_a_ticks == tuple(range(0, 30, 2))



def _tensor_vector(
    left: tuple[complex | float | int, ...],
    right: tuple[complex | float | int, ...],
) -> tuple[complex, ...]:
    return tuple(
        complex(a) * complex(b)
        for a in left
        for b in right
    )


def _fourier_character(
    modulus: int,
    character: int,
) -> tuple[complex, ...]:
    return tuple(
        complex(
            cos(2.0 * pi * character * tick / modulus),
            sin(2.0 * pi * character * tick / modulus),
        )
        for tick in range(modulus)
    )


def _assert_vector_close(
    left: tuple[complex | float | int, ...],
    right: tuple[complex | float | int, ...],
    *,
    atol: float = 1.0e-10,
) -> None:
    assert len(left) == len(right)
    assert max(
        (abs(complex(a) - complex(b)) for a, b in zip(left, right)),
        default=0.0,
    ) <= atol


def test_arpl30_s3_state_irrep_factor_is_exact():
    identity = Operator("I", lambda current: current)
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    states = (state(0), state(1), state(2))

    orbit_transition = fixed_word_transition_matrix(
        states,
        (left, right, identity),
    )
    orbit_laplacian = transport_laplacian(
        orbit_transition,
    )
    state_factor = (
        (2, -1, -1),
        (-1, 2, -1),
        (-1, -1, 2),
    )

    assert orbit_laplacian == state_factor

    symmetric = (1, 1, 1)
    standard_a = (1, -1, 0)
    standard_b = (1, 1, -2)

    assert matrix_vector(state_factor, symmetric) == (0, 0, 0)
    assert matrix_vector(state_factor, standard_a) == (3, -3, 0)
    assert matrix_vector(state_factor, standard_b) == (3, 3, -6)


def test_arpl30_odd_projector_preserves_refinement_sector_exactly():
    detail = refinement_detail_matrix(6, 30)
    odd_projector = tuple(
        tuple(
            1 if i == j and i % 2 == 1 else 0
            for j in range(30)
        )
        for i in range(30)
    )

    assert matrix_multiply(
        detail,
        odd_projector,
    ) == matrix_multiply(
        odd_projector,
        detail,
    )


def test_arpl30_s3_fourier_selection_rule_is_exact_up_to_character_roundoff():
    identity = Operator("I", lambda current: current)
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    law = RelationalPhaseLaw(
        (
            PhaseChannel("p5", 2, target=1, weight=Fraction(2, 1)),
            PhaseChannel("p7", 3, target=1, weight=Fraction(4, 3)),
            PhaseChannel("p11", 5, target=2, weight=Fraction(8, 7)),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(left, 0),
            PhaseOrderBinding(right, 1),
            PhaseOrderBinding(identity, 2),
        ),
    )
    operator = build_fractal_orbital_cymatic_operator(
        controller,
        (state(0), state(1), state(2)),
        coarse_modulus=6,
        alpha=1,
        beta=1,
        gamma=1,
        eta=1,
    )

    symmetric_state = (1, 1, 1)
    standard_state = (1, -1, 0)

    for character in (0, 1, 5, 7, 10, 14):
        partner = character + 15
        phase = _fourier_character(30, character)
        partner_phase = _fourier_character(30, partner)

        theta = pi * character / 30
        phase_eigenvalue = 4.0 * sin(theta) ** 2
        detail_eigenvalue = 0 if character % 5 == 0 else 1

        symmetric_vector = _tensor_vector(
            symmetric_state,
            phase,
        )
        symmetric_expected = tuple(
            (phase_eigenvalue + detail_eigenvalue) * value
            for value in symmetric_vector
        )
        _assert_vector_close(
            matrix_vector(
                operator.matrix,
                symmetric_vector,
            ),
            symmetric_expected,
        )

        standard_vector = _tensor_vector(
            standard_state,
            phase,
        )
        standard_partner = _tensor_vector(
            standard_state,
            partner_phase,
        )
        diagonal = (
            3.0
            + phase_eigenvalue
            + detail_eigenvalue
            + 1.5
        )
        standard_expected = tuple(
            diagonal * value - 1.5 * partner_value
            for value, partner_value
            in zip(standard_vector, standard_partner)
        )
        _assert_vector_close(
            matrix_vector(
                operator.matrix,
                standard_vector,
            ),
            standard_expected,
        )


def test_arpl30_standard_pair_closed_form_matches_full_matrix_spectrum():
    identity = Operator("I", lambda current: current)
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    law = RelationalPhaseLaw(
        (
            PhaseChannel("p5", 2, target=1),
            PhaseChannel("p7", 3, target=1),
            PhaseChannel("p11", 5, target=2),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(left, 0),
            PhaseOrderBinding(right, 1),
            PhaseOrderBinding(identity, 2),
        ),
    )
    operator = build_fractal_orbital_cymatic_operator(
        controller,
        (state(0), state(1), state(2)),
        coarse_modulus=6,
        alpha=1,
        beta=1,
        gamma=1,
        eta=1,
    )

    standard_state = (1, -1, 0)

    for character in (0, 5, 10):
        partner = character + 15
        phase = _fourier_character(30, character)
        partner_phase = _fourier_character(30, partner)
        left_vector = _tensor_vector(standard_state, phase)
        right_vector = _tensor_vector(standard_state, partner_phase)

        lambda_left = 4.0 * sin(pi * character / 30) ** 2
        lambda_right = 4.0 - lambda_left
        detail = 0

        a = 3.0 + lambda_left + detail + 1.5
        d = 3.0 + lambda_right + detail + 1.5
        b = -1.5
        center = 0.5 * (a + d)
        radius = (
            ((a - d) * 0.5) ** 2 + b ** 2
        ) ** 0.5
        eigenvalues = (
            center - radius,
            center + radius,
        )

        for eigenvalue in eigenvalues:
            if abs(b) <= 1.0e-15:
                ratio = 0.0
            else:
                ratio = -(a - eigenvalue) / b
            candidate = tuple(
                value + ratio * partner_value
                for value, partner_value
                in zip(left_vector, right_vector)
            )
            acted = matrix_vector(
                operator.matrix,
                candidate,
            )
            expected = tuple(
                eigenvalue * value
                for value in candidate
            )
            _assert_vector_close(
                acted,
                expected,
                atol=2.0e-9,
            )


def test_three_state_projector_helper_is_exact():
    trivial, standard = three_state_permutation_irrep_projectors()

    assert matrix_multiply(trivial, trivial) == trivial
    assert matrix_multiply(standard, standard) == standard
    assert matrix_multiply(trivial, standard) == (
        (Fraction(0), Fraction(0), Fraction(0)),
        (Fraction(0), Fraction(0), Fraction(0)),
        (Fraction(0), Fraction(0), Fraction(0)),
    )
    assert matrix_multiply(standard, trivial) == (
        (Fraction(0), Fraction(0), Fraction(0)),
        (Fraction(0), Fraction(0), Fraction(0)),
        (Fraction(0), Fraction(0), Fraction(0)),
    )

    state_factor = (
        (2, -1, -1),
        (-1, 2, -1),
        (-1, -1, 2),
    )
    assert tuple(
        tuple(3 * value for value in row)
        for row in standard
    ) == state_factor


def test_arpl30_fourier_pair_preserves_refinement_origin():
    origins = {
        2: [],
        6: [],
        30: [],
    }
    for character in range(30):
        origins[
            refinement_character_origin(
                (2, 6, 30),
                character,
            )
        ].append(character)

    assert tuple(origins[2]) == (0, 15)
    assert tuple(origins[6]) == (5, 10, 20, 25)
    assert len(origins[30]) == 24

    for character in range(15):
        left, right = parity_fourier_pair(30, character)
        assert refinement_character_origin(
            (2, 6, 30),
            left,
        ) == refinement_character_origin(
            (2, 6, 30),
            right,
        )


def test_arpl30_analytic_standard_blocks_have_exact_selection_metadata():
    blocks = tuple(
        build_parity_coupled_fourier_block(
            modulus=30,
            phase_index=character,
            refinement_levels=(2, 6, 30),
            alpha=1,
            beta=1,
            gamma=1,
            eta=1,
            orbital_sector_eigenvalue=3,
            coupling_sector_eigenvalue=3,
        )
        for character in range(15)
    )

    assert len(blocks) == 15
    assert tuple(
        block.refinement_origin
        for block in blocks
        if block.phase_index in (0, 5, 10)
    ) == (2, 6, 6)
    assert sum(
        2.0 * (
            block.matrix[0][0]
            + block.matrix[1][1]
        )
        for block in blocks
    ) == 438.0

    for block in blocks:
        assert block.paired_phase_index == block.phase_index + 15
        assert block.matrix[0][1] == -1.5
        assert block.matrix[1][0] == -1.5
        assert block.eigenvalues[0] <= block.eigenvalues[1]



def test_parity_refinement_compatibility_theorem_matches_exact_matrices():
    for fine_modulus in (6, 10, 12, 18, 30):
        odd_projector = tuple(
            tuple(
                1 if i == j and i % 2 == 1 else 0
                for j in range(fine_modulus)
            )
            for i in range(fine_modulus)
        )

        divisors = tuple(
            coarse
            for coarse in range(1, fine_modulus + 1)
            if fine_modulus % coarse == 0
        )

        for coarse_modulus in divisors:
            detail = refinement_detail_matrix(
                coarse_modulus,
                fine_modulus,
            )
            left = matrix_multiply(
                detail,
                odd_projector,
            )
            right = matrix_multiply(
                odd_projector,
                detail,
            )
            commutator = tuple(
                tuple(
                    a - b
                    for a, b in zip(left_row, right_row)
                )
                for left_row, right_row in zip(left, right)
            )
            frobenius_squared = sum(
                value * value
                for row in commutator
                for value in row
            )

            assert parity_refinement_is_compatible(
                coarse_modulus,
                fine_modulus,
            ) == (coarse_modulus % 2 == 0)

            assert frobenius_squared == (
                parity_refinement_commutator_frobenius_squared(
                    coarse_modulus,
                    fine_modulus,
                )
            )

    try:
        parity_refinement_is_compatible(3, 9)
    except ValueError as exc:
        assert "even fine modulus" in str(exc)
    else:
        raise AssertionError(
            "parity refinement compatibility must reject odd fine clocks"
        )


def test_coupling_energy_period_compresses_word_period_on_arpl30_fixture():
    identity = Operator("I", lambda current: current)
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    law = RelationalPhaseLaw(
        (
            PhaseChannel("p5", 2, target=1),
            PhaseChannel("p7", 3, target=1),
            PhaseChannel("p11", 5, target=2),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(left, 0),
            PhaseOrderBinding(right, 1),
            PhaseOrderBinding(identity, 2),
        ),
    )
    states = (state(0), state(1), state(2))

    word_graph = build_phase_word_graph(controller)
    behavior = quotient_phase_word_graph_by_behavior(
        controller,
        states,
    )
    report = phase_operator_coupling_report(
        controller,
        states,
    )
    profile = coupling_energy_phase_profile(report)

    assert law.common_modulus == 30
    assert word_graph.minimal_period == 30
    assert behavior.behavioral_period == 2
    assert profile.minimal_period == 2

    assert word_graph.minimal_period % behavior.behavioral_period == 0
    assert behavior.behavioral_period % profile.minimal_period == 0
    assert law.common_modulus % word_graph.minimal_period == 0

    assert profile.fourier_block_size_bound == 2
    assert profile.fourier_block_count == 15
    assert profile.fourier_cosets == tuple(
        (character, character + 15)
        for character in range(15)
    )

    state_factor = (
        (2, -1, -1),
        (-1, 2, -1),
        (-1, -1, 2),
    )
    zero = (
        (0, 0, 0),
        (0, 0, 0),
        (0, 0, 0),
    )
    assert profile.phase_blocks == tuple(
        state_factor if phase % 2 else zero
        for phase in range(30)
    )


def test_identity_action_has_unit_coupling_period_despite_full_word_period():
    identity_a = Operator("A", lambda current: current)
    identity_b = Operator("B", lambda current: current)
    identity_c = Operator("C", lambda current: current)
    law = RelationalPhaseLaw(
        (
            PhaseChannel("p5", 2, target=1),
            PhaseChannel("p7", 3, target=1),
            PhaseChannel("p11", 5, target=2),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(identity_a, 0),
            PhaseOrderBinding(identity_b, 1),
            PhaseOrderBinding(identity_c, 2),
        ),
    )

    word_graph = build_phase_word_graph(controller)
    report = phase_operator_coupling_report(
        controller,
        (state(0),),
    )
    profile = coupling_energy_phase_profile(report)

    assert word_graph.minimal_period == 30
    assert profile.minimal_period == 1
    assert profile.fourier_block_size_bound == 1
    assert profile.fourier_block_count == 30
    assert all(len(coset) == 1 for coset in profile.fourier_cosets)


def test_periodic_fourier_cosets_and_refinement_compatibility_are_general():
    for modulus in (12, 18, 30, 60):
        divisors = tuple(
            period
            for period in range(1, modulus + 1)
            if modulus % period == 0
        )

        for period in divisors:
            cosets = periodic_fourier_cosets(
                modulus,
                period,
            )
            flattened = tuple(
                character
                for coset in cosets
                for character in coset
            )

            assert len(cosets) == modulus // period
            assert all(len(coset) == period for coset in cosets)
            assert tuple(sorted(flattened)) == tuple(range(modulus))

            for coarse in divisors:
                assert periodic_mask_refinement_is_compatible(
                    period,
                    coarse,
                    modulus,
                ) == (coarse % period == 0)

    assert combined_periodic_fourier_cosets(
        60,
        (2, 3, 5),
    ) == periodic_fourier_cosets(
        60,
        30,
    )


def test_phase_operator_period_hierarchy_closes_exactly_on_arpl30_controls():
    law = RelationalPhaseLaw(
        (
            PhaseChannel("p5", 2, target=1),
            PhaseChannel("p7", 3, target=1),
            PhaseChannel("p11", 5, target=2),
        )
    )

    identity_a = Operator("A", lambda current: current)
    identity_b = Operator("B", lambda current: current)
    identity_c = Operator("C", lambda current: current)
    identity_controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(identity_a, 0),
            PhaseOrderBinding(identity_b, 1),
            PhaseOrderBinding(identity_c, 2),
        ),
    )
    identity_hierarchy = build_phase_operator_period_hierarchy(
        identity_controller,
        (state(0),),
    )

    assert identity_hierarchy == PhaseOperatorPeriodHierarchy(
        phase_period=30,
        word_period=30,
        behavior_period=1,
        coupling_period=1,
    )
    assert identity_hierarchy.directed_residual_period == 1
    assert identity_hierarchy.coupling_energy_period == 1
    assert identity_hierarchy.spectral_phase_block_size_bound == 1

    identity = Operator("I", lambda current: current)
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    coupled_controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(left, 0),
            PhaseOrderBinding(right, 1),
            PhaseOrderBinding(identity, 2),
        ),
    )
    coupled_hierarchy = build_phase_operator_period_hierarchy(
        coupled_controller,
        (state(0), state(1), state(2)),
    )

    assert coupled_hierarchy == PhaseOperatorPeriodHierarchy(
        phase_period=30,
        word_period=30,
        behavior_period=2,
        coupling_period=2,
    )
    assert coupled_hierarchy.directed_residual_period == 2
    assert coupled_hierarchy.coupling_energy_period == 2
    assert coupled_hierarchy.spectral_phase_block_size_bound == 2


def test_phase_operator_period_hierarchy_fails_closed_on_nondividing_periods():
    invalid = (
        (30, 4, 2, 1),
        (30, 30, 4, 2),
        (30, 30, 2, 3),
    )

    for phase_period, word_period, behavior_period, coupling_period in invalid:
        try:
            PhaseOperatorPeriodHierarchy(
                phase_period=phase_period,
                word_period=word_period,
                behavior_period=behavior_period,
                coupling_period=coupling_period,
            )
        except ValueError:
            pass
        else:
            raise AssertionError(
                "non-dividing period hierarchy must fail closed"
            )


def test_generic_periodic_mask_refinement_rule_matches_exact_commutators():
    for fine_modulus in (12, 18, 30):
        divisors = tuple(
            value
            for value in range(1, fine_modulus + 1)
            if fine_modulus % value == 0
        )

        for selector_period in divisors:
            selector = tuple(
                tuple(
                    (tick % selector_period)
                    if row == tick
                    else 0
                    for tick in range(fine_modulus)
                )
                for row in range(fine_modulus)
            )

            for coarse_modulus in divisors:
                detail = refinement_detail_matrix(
                    coarse_modulus,
                    fine_modulus,
                )
                left = matrix_multiply(detail, selector)
                right = matrix_multiply(selector, detail)
                commutes = left == right

                assert commutes == periodic_mask_refinement_is_compatible(
                    selector_period,
                    coarse_modulus,
                    fine_modulus,
                )


def test_phase_origin_translation_conjugates_full_cymatic_operator_exactly():
    identity = Operator("I", lambda current: current)
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    law = RelationalPhaseLaw(
        (
            PhaseChannel("p5", 2, target=1),
            PhaseChannel("p7", 3, target=1),
            PhaseChannel("p11", 5, target=2),
        )
    )
    states = (state(0), state(1), state(2))

    for shift in (1, 2, 7, 13):
        shifted_law = law.shift_targets(-shift)
        controller = MatchedPhaseWordController(
            law,
            (
                PhaseOrderBinding(left, 0),
                PhaseOrderBinding(right, 1),
                PhaseOrderBinding(identity, 2),
            ),
        )
        shifted_controller = MatchedPhaseWordController(
            shifted_law,
            (
                PhaseOrderBinding(left, 0),
                PhaseOrderBinding(right, 1),
                PhaseOrderBinding(identity, 2),
            ),
        )

        phase_translation = phase_translation_matrix(
            law.common_modulus,
            shift,
        )
        joint_translation = kronecker_product(
            identity_matrix(len(states)),
            phase_translation,
        )

        joint = joint_phase_operator_transition_matrix(
            controller,
            states,
        )
        shifted_joint = joint_phase_operator_transition_matrix(
            shifted_controller,
            states,
        )
        assert shifted_joint == matrix_multiply(
            matrix_multiply(
                joint_translation,
                joint,
            ),
            transpose(joint_translation),
        )

        original = build_fractal_orbital_cymatic_operator(
            controller,
            states,
            coarse_modulus=6,
            alpha=1,
            beta=1,
            gamma=1,
            eta=1,
        )
        shifted = build_fractal_orbital_cymatic_operator(
            shifted_controller,
            states,
            coarse_modulus=6,
            alpha=1,
            beta=1,
            gamma=1,
            eta=1,
        )

        assert shifted.matrix == matrix_multiply(
            matrix_multiply(
                joint_translation,
                original.matrix,
            ),
            transpose(joint_translation),
        )


def test_directed_residual_period_can_exceed_energy_period():
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    law = RelationalPhaseLaw(
        (
            PhaseChannel("q2", 2, target=0),
            PhaseChannel("q3", 3, target=0),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(left, 0),
            PhaseOrderBinding(right, 1),
        ),
    )
    states = (state(0), state(1), state(2))

    behavior = quotient_phase_word_graph_by_behavior(
        controller,
        states,
    )
    report = phase_operator_coupling_report(
        controller,
        states,
        reference_word=(),
    )
    residual_profile = coupling_residual_phase_profile(report)
    energy_profile = coupling_energy_phase_profile(report)

    assert behavior.behavioral_period == 2
    assert residual_profile.minimal_period == 2
    assert energy_profile.minimal_period == 1

    assert residual_profile.phase_blocks[0] != residual_profile.phase_blocks[1]
    assert all(
        block == energy_profile.phase_blocks[0]
        for block in energy_profile.phase_blocks
    )


def test_directed_residual_period_matches_behavior_period_on_matched_arpl30_fixture():
    identity = Operator("I", lambda current: current)
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    law = RelationalPhaseLaw(
        (
            PhaseChannel("p5", 2, target=1),
            PhaseChannel("p7", 3, target=1),
            PhaseChannel("p11", 5, target=2),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(left, 0),
            PhaseOrderBinding(right, 1),
            PhaseOrderBinding(identity, 2),
        ),
    )
    states = (state(0), state(1), state(2))

    behavior = quotient_phase_word_graph_by_behavior(
        controller,
        states,
    )
    report = phase_operator_coupling_report(
        controller,
        states,
    )
    residual_profile = coupling_residual_phase_profile(report)
    energy_profile = coupling_energy_phase_profile(report)

    assert behavior.behavioral_period == 2
    assert residual_profile.minimal_period == behavior.behavioral_period
    assert energy_profile.minimal_period == 2


def test_phase_origin_translation_rotates_coupling_profiles_and_preserves_hierarchy():
    identity = Operator("I", lambda current: current)
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    law = RelationalPhaseLaw(
        (
            PhaseChannel("p5", 2, target=1),
            PhaseChannel("p7", 3, target=1),
            PhaseChannel("p11", 5, target=2),
        )
    )
    states = (state(0), state(1), state(2))

    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(left, 0),
            PhaseOrderBinding(right, 1),
            PhaseOrderBinding(identity, 2),
        ),
    )
    original_report = phase_operator_coupling_report(
        controller,
        states,
    )
    original_residual = coupling_residual_phase_profile(
        original_report,
    )
    original_energy = coupling_energy_phase_profile(
        original_report,
    )
    original_hierarchy = build_phase_operator_period_hierarchy(
        controller,
        states,
    )

    for shift in (1, 2, 7, 13):
        shifted_controller = MatchedPhaseWordController(
            law.shift_targets(-shift),
            (
                PhaseOrderBinding(left, 0),
                PhaseOrderBinding(right, 1),
                PhaseOrderBinding(identity, 2),
            ),
        )
        shifted_report = phase_operator_coupling_report(
            shifted_controller,
            states,
        )
        shifted_residual = coupling_residual_phase_profile(
            shifted_report,
        )
        shifted_energy = coupling_energy_phase_profile(
            shifted_report,
        )
        shifted_hierarchy = build_phase_operator_period_hierarchy(
            shifted_controller,
            states,
        )

        assert shifted_residual.minimal_period == original_residual.minimal_period
        assert shifted_energy.minimal_period == original_energy.minimal_period
        assert shifted_hierarchy == original_hierarchy

        assert shifted_residual.phase_blocks == tuple(
            original_residual.phase_blocks[
                (phase + shift) % law.common_modulus
            ]
            for phase in range(law.common_modulus)
        )
        assert shifted_energy.phase_blocks == tuple(
            original_energy.phase_blocks[
                (phase + shift) % law.common_modulus
            ]
            for phase in range(law.common_modulus)
        )


def test_arpl30_unit_block_spectrum_has_exact_gap_and_expected_multiplicities():
    trivial = tuple(
        cyclic_laplacian_eigenvalue(30, character)
        + (0 if character % 5 == 0 else 1)
        for character in range(30)
    )

    standard = []
    for character in range(15):
        block = build_parity_coupled_fourier_block(
            modulus=30,
            phase_index=character,
            refinement_levels=(2, 6, 30),
            alpha=1,
            beta=1,
            gamma=1,
            eta=1,
            orbital_sector_eigenvalue=3,
            coupling_sector_eigenvalue=3,
        )
        for eigenvalue in block.eigenvalues:
            standard.extend((eigenvalue, eigenvalue))

    spectrum = tuple(sorted(trivial + tuple(standard)))

    assert len(spectrum) == 90
    assert abs(spectrum[0]) < 1.0e-12
    assert abs(spectrum[1] - 1.0) < 1.0e-12
    assert abs(spectrum[2] - 1.0) < 1.0e-12
    assert sum(abs(value) < 1.0e-12 for value in spectrum) == 1
    assert sum(abs(value - 1.0) < 1.0e-12 for value in spectrum) == 2
    assert sum(abs(value - 4.0) < 1.0e-12 for value in spectrum) == 3

    assert min(standard) >= 4.0 - 1.0e-12

    clusters = []
    for value in spectrum:
        if clusters and abs(value - clusters[-1][0]) < 1.0e-10:
            clusters[-1][1] += 1
        else:
            clusters.append([value, 1])

    assert len(clusters) == 31
    assert sum(multiplicity for _, multiplicity in clusters) == 90


def test_periodic_selector_activation_level_matches_fourier_origin_mixing():
    towers = (
        (2, 6, 30),
        (3, 6, 12),
        (4, 12, 24),
    )

    for levels in towers:
        fine = levels[-1]
        periods = tuple(
            period
            for period in range(1, fine + 1)
            if fine % period == 0
        )

        for selector_period in periods:
            activation = periodic_mask_refinement_activation_level(
                selector_period,
                levels,
            )
            expected_activation = next(
                level
                for level in levels
                if level % selector_period == 0
            )
            assert activation == expected_activation

            preserves_origins = periodic_mask_preserves_refinement_origin_partition(
                selector_period,
                levels,
            )
            assert preserves_origins == (
                selector_period != 0
                and levels[0] % selector_period == 0
            )

            cosets = periodic_fourier_cosets(
                fine,
                selector_period,
            )
            coset_origins = tuple(
                frozenset(
                    refinement_character_origin(
                        levels,
                        character,
                    )
                    for character in coset
                )
                for coset in cosets
            )
            assert all(
                len(origins) == 1
                for origins in coset_origins
            ) == preserves_origins


def test_combined_selector_period_sets_joint_refinement_activation_scale():
    levels = (2, 6, 30)

    cases = (
        ((1,), 1, 2),
        ((2,), 2, 2),
        ((2, 3), 6, 6),
        ((3,), 3, 6),
        ((2, 5), 10, 30),
        ((3, 5), 15, 30),
        ((2, 3, 5), 30, 30),
    )

    for periods, joint_period, activation in cases:
        assert combined_periodic_selector_period(
            levels[-1],
            periods,
        ) == joint_period
        assert periodic_mask_refinement_activation_level(
            joint_period,
            levels,
        ) == activation


def test_exact_harmonic_support_can_be_sparse_without_reducing_minimal_period():
    field = (
        ((1,),),
        ((0,),),
        ((-1,),),
        ((0,),),
    )

    support = exact_matrix_harmonic_support(field)

    assert support.clock_modulus == 4
    assert support.minimal_period == 4
    assert support.active_period_indices == (1, 3)
    assert support.active_orders == (4,)
    assert support.lifted_clock_indices == (1, 3)
    assert support.mixing_component_size == 4
    assert support.mixing_components == ((0, 1, 2, 3),)
    assert support.support_generates_minimal_period


def test_arpl30_exact_harmonic_support_resolves_state_irreps():
    identity = Operator("I", lambda current: current)
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    law = RelationalPhaseLaw(
        (
            PhaseChannel("p5", 2, target=1),
            PhaseChannel("p7", 3, target=1),
            PhaseChannel("p11", 5, target=2),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(left, 0),
            PhaseOrderBinding(right, 1),
            PhaseOrderBinding(identity, 2),
        ),
    )
    report = phase_operator_coupling_report(
        controller,
        (state(0), state(1), state(2)),
    )
    profile = coupling_energy_phase_profile(report)

    global_support = exact_matrix_harmonic_support(
        profile.phase_blocks,
    )
    trivial, standard = three_state_permutation_irrep_projectors()
    trivial_support = exact_invariant_sector_harmonic_support(
        profile.phase_blocks,
        trivial,
    )
    standard_support = exact_invariant_sector_harmonic_support(
        profile.phase_blocks,
        standard,
    )

    assert global_support.minimal_period == 2
    assert global_support.active_period_indices == (0, 1)
    assert global_support.active_orders == (1, 2)
    assert global_support.lifted_clock_indices == (0, 15)
    assert global_support.mixing_component_size == 2
    assert global_support.mixing_components == tuple(
        (character, character + 15)
        for character in range(15)
    )

    assert trivial_support.zero_field
    assert trivial_support.minimal_period == 1
    assert trivial_support.active_period_indices == ()
    assert trivial_support.lifted_clock_indices == ()
    assert trivial_support.mixing_component_size == 1
    assert trivial_support.mixing_components == tuple(
        (character,)
        for character in range(30)
    )

    assert not standard_support.zero_field
    assert standard_support.minimal_period == 2
    assert standard_support.active_period_indices == (0, 1)
    assert standard_support.lifted_clock_indices == (0, 15)
    assert standard_support.mixing_component_size == 2
    assert standard_support.mixing_components == global_support.mixing_components


def test_sector_harmonic_support_rejects_noninvariant_projector():
    field = (
        (
            (0, 0, 0),
            (0, 0, 0),
            (0, 0, 0),
        ),
        (
            (2, -1, -1),
            (-1, 2, -1),
            (-1, -1, 2),
        ),
    )
    noninvariant = (
        (1, 0, 0),
        (0, 0, 0),
        (0, 0, 0),
    )

    try:
        exact_invariant_sector_harmonic_support(
            field,
            noninvariant,
        )
    except ValueError as exc:
        assert "commute" in str(exc)
    else:
        raise AssertionError(
            "non-invariant sector projector must fail closed"
        )


def test_exact_harmonic_support_generates_its_minimal_period_on_small_scalar_fields():
    alphabet = (-1, 0, 1)

    for clock in range(1, 7):
        for values in product(alphabet, repeat=clock):
            field = tuple(
                ((value,),)
                for value in values
            )
            support = exact_matrix_harmonic_support(field)

            assert support.support_generates_minimal_period
            assert support.mixing_component_size == support.minimal_period
            assert len(support.mixing_components) == (
                support.clock_modulus // support.minimal_period
            )


def test_gram_harmonic_transfer_can_erase_directed_harmonic():
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    law = RelationalPhaseLaw(
        (
            PhaseChannel("q2", 2, target=0),
            PhaseChannel("q3", 3, target=0),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(left, 0),
            PhaseOrderBinding(right, 1),
        ),
    )
    states = (state(0), state(1), state(2))

    report = phase_operator_coupling_report(
        controller,
        states,
        reference_word=(),
    )
    residual = coupling_residual_phase_profile(report)
    energy = coupling_energy_phase_profile(report)
    transfer = gram_harmonic_transfer_report(
        residual,
        energy,
    )

    assert transfer.residual_support.minimal_period == 2
    assert transfer.energy_support.minimal_period == 1
    assert transfer.residual_support.lifted_clock_indices == (0, 3)
    assert transfer.energy_support.lifted_clock_indices == (0,)
    assert transfer.quadratic_closure == (0, 3)
    assert transfer.retained_indices == (0,)
    assert transfer.residual_only_indices == (3,)
    assert transfer.energy_only_indices == ()
    assert transfer.quadratic_support_gate_passes


def test_gram_harmonic_transfer_can_generate_quadratic_harmonics():
    residual_field = (
        ((1,),),
        ((0,),),
        ((-1,),),
        ((0,),),
    )
    energy_field = tuple(
        ((matrix[0][0] * matrix[0][0],),)
        for matrix in residual_field
    )

    residual_support = exact_matrix_harmonic_support(
        residual_field,
    )
    energy_support = exact_matrix_harmonic_support(
        energy_field,
    )

    assert residual_support.active_period_indices == (1, 3)
    assert energy_support.active_period_indices == (0, 2)
    assert cyclic_support_sumset(
        residual_support.lifted_clock_indices,
        4,
    ) == (0, 2)

    assert set(
        energy_support.lifted_clock_indices
    ).issubset(
        set(
            cyclic_support_sumset(
                residual_support.lifted_clock_indices,
                4,
            )
        )
    )
    assert set(energy_support.lifted_clock_indices) - set(
        residual_support.lifted_clock_indices
    ) == {0, 2}


def test_matched_arpl30_gram_harmonic_transfer_retains_full_period_two_support():
    identity = Operator("I", lambda current: current)
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    law = RelationalPhaseLaw(
        (
            PhaseChannel("p5", 2, target=1),
            PhaseChannel("p7", 3, target=1),
            PhaseChannel("p11", 5, target=2),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(left, 0),
            PhaseOrderBinding(right, 1),
            PhaseOrderBinding(identity, 2),
        ),
    )
    states = (state(0), state(1), state(2))

    report = phase_operator_coupling_report(
        controller,
        states,
    )
    residual = coupling_residual_phase_profile(report)
    energy = coupling_energy_phase_profile(report)
    transfer = gram_harmonic_transfer_report(
        residual,
        energy,
    )

    assert transfer.residual_support.lifted_clock_indices == (0, 15)
    assert transfer.energy_support.lifted_clock_indices == (0, 15)
    assert transfer.quadratic_closure == (0, 15)
    assert transfer.retained_indices == (0, 15)
    assert transfer.residual_only_indices == ()
    assert transfer.energy_only_indices == ()
    assert transfer.quadratic_support_gate_passes


def test_exact_harmonic_layer_rejects_zero_dimension_and_zero_sector():
    try:
        exact_matrix_harmonic_support(
            ((),),
        )
    except ValueError as exc:
        assert "dimension" in str(exc)
    else:
        raise AssertionError(
            "zero-dimensional matrix field must fail closed"
        )

    field = (
        (
            (1, 0),
            (0, 1),
        ),
    )
    zero_projector = (
        (0, 0),
        (0, 0),
    )

    try:
        exact_invariant_sector_harmonic_support(
            field,
            zero_projector,
        )
    except ValueError as exc:
        assert "non-zero" in str(exc)
    else:
        raise AssertionError(
            "zero sector projector must fail closed"
        )


def test_gram_harmonic_closure_exhaustive_small_scalar_fields():
    alphabet = (-1, 0, 1)

    for clock in range(1, 8):
        for values in product(alphabet, repeat=clock):
            residual_field = tuple(
                ((value,),)
                for value in values
            )
            energy_field = tuple(
                ((value * value,),)
                for value in values
            )

            residual_support = exact_matrix_harmonic_support(
                residual_field,
            )
            energy_support = exact_matrix_harmonic_support(
                energy_field,
            )
            quadratic_closure = cyclic_support_sumset(
                residual_support.lifted_clock_indices,
                clock,
            )

            assert set(
                energy_support.lifted_clock_indices
            ).issubset(
                set(quadratic_closure)
            )
            assert (
                residual_support.mixing_component_size
                == residual_support.minimal_period
            )


def test_exact_invariant_sector_decomposition_reconstructs_arpl30_global_support():
    identity = Operator("I", lambda current: current)
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    law = RelationalPhaseLaw(
        (
            PhaseChannel("p5", 2, target=1),
            PhaseChannel("p7", 3, target=1),
            PhaseChannel("p11", 5, target=2),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(left, 0),
            PhaseOrderBinding(right, 1),
            PhaseOrderBinding(identity, 2),
        ),
    )
    report = phase_operator_coupling_report(
        controller,
        (state(0), state(1), state(2)),
    )
    profile = coupling_energy_phase_profile(report)
    trivial, standard = three_state_permutation_irrep_projectors()

    decomposition = exact_invariant_sector_harmonic_decomposition(
        profile.phase_blocks,
        (trivial, standard),
    )

    assert decomposition.global_support.minimal_period == 2
    assert decomposition.sector_period_lcm == 2
    assert tuple(
        support.minimal_period
        for support in decomposition.sector_supports
    ) == (1, 2)
    assert decomposition.support_union_indices == (0, 15)
    assert decomposition.global_support.lifted_clock_indices == (0, 15)

    assert decomposition.sector_supports[0].zero_field
    assert decomposition.sector_supports[1].active_period_indices == (0, 1)


def test_exact_invariant_sector_decomposition_fails_on_incomplete_or_overlapping_family():
    field = (
        (
            (1, 0),
            (0, 2),
        ),
        (
            (2, 0),
            (0, 3),
        ),
    )
    left = (
        (1, 0),
        (0, 0),
    )
    right = (
        (0, 0),
        (0, 1),
    )

    try:
        exact_invariant_sector_harmonic_decomposition(
            field,
            (left,),
        )
    except ValueError as exc:
        assert "resolution of identity" in str(exc)
    else:
        raise AssertionError(
            "incomplete projector family must fail closed"
        )

    try:
        exact_invariant_sector_harmonic_decomposition(
            field,
            (left, left, right),
        )
    except ValueError as exc:
        assert "orthogonal" in str(exc)
    else:
        raise AssertionError(
            "overlapping projector family must fail closed"
        )


def test_exact_invariant_sector_periods_reconstruct_lcm_six_generically():
    first = (0, 1)
    second = (0, 1, -1)

    field = tuple(
        (
            (first[tick % 2], 0),
            (0, second[tick % 3]),
        )
        for tick in range(6)
    )
    projector_first = (
        (1, 0),
        (0, 0),
    )
    projector_second = (
        (0, 0),
        (0, 1),
    )

    decomposition = exact_invariant_sector_harmonic_decomposition(
        field,
        (projector_first, projector_second),
    )

    assert tuple(
        support.minimal_period
        for support in decomposition.sector_supports
    ) == (2, 3)
    assert decomposition.sector_period_lcm == 6
    assert decomposition.global_support.minimal_period == 6
    assert decomposition.support_union_indices == (
        decomposition.global_support.lifted_clock_indices
    )


def test_lagged_orientation_tensor_recovers_direction_lost_by_gram():
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    law = RelationalPhaseLaw(
        (
            PhaseChannel("q2", 2, target=0),
            PhaseChannel("q3", 3, target=0),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(left, 0),
            PhaseOrderBinding(right, 1),
        ),
    )
    states = (state(0), state(1), state(2))

    report = phase_operator_coupling_report(
        controller,
        states,
        reference_word=(),
    )
    residual = coupling_residual_phase_profile(report)
    energy = coupling_energy_phase_profile(report)
    lagged = lagged_cross_response_profile(
        residual,
        lag=1,
    )

    assert residual.minimal_period == 2
    assert energy.minimal_period == 1
    assert lagged.cross_period == 2
    assert lagged.symmetric_period == 1
    assert lagged.orientation_period == 2
    assert lagged.has_directed_orientation
    assert lagged.orientation_frobenius_squared == (
        Fraction(27, 2),
    ) * law.common_modulus
    assert lagged.mean_orientation_frobenius_squared == Fraction(27, 2)

    for phase, tensor in enumerate(lagged.orientation_tensors):
        assert transpose(tensor) == tuple(
            tuple(-value for value in row)
            for row in tensor
        )
        assert tensor == tuple(
            tuple(
                (-1 if phase % 2 else 1) * value
                for value in row
            )
            for row in lagged.orientation_tensors[0]
        )


def test_lagged_orientation_tensor_is_zero_for_identity_action_control():
    identity_a = Operator("A", lambda current: current)
    identity_b = Operator("B", lambda current: current)
    identity_c = Operator("C", lambda current: current)
    law = RelationalPhaseLaw(
        (
            PhaseChannel("p5", 2, target=1),
            PhaseChannel("p7", 3, target=1),
            PhaseChannel("p11", 5, target=2),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(identity_a, 0),
            PhaseOrderBinding(identity_b, 1),
            PhaseOrderBinding(identity_c, 2),
        ),
    )
    report = phase_operator_coupling_report(
        controller,
        (state(0),),
    )
    residual = coupling_residual_phase_profile(report)
    lagged = lagged_cross_response_profile(
        residual,
        lag=1,
    )

    assert not lagged.has_directed_orientation
    assert lagged.cross_period == 1
    assert lagged.symmetric_period == 1
    assert lagged.orientation_period == 1
    assert lagged.mean_orientation_frobenius_squared == 0

    try:
        lagged_cross_response_profile(
            residual,
            lag=law.common_modulus,
        )
    except ValueError as exc:
        assert "non-zero cyclic lag" in str(exc)
    else:
        raise AssertionError(
            "zero cyclic lag must fail closed"
        )


def test_lagged_orientation_harmonic_matches_gram_lost_harmonic_on_control():
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    law = RelationalPhaseLaw(
        (
            PhaseChannel("q2", 2, target=0),
            PhaseChannel("q3", 3, target=0),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(left, 0),
            PhaseOrderBinding(right, 1),
        ),
    )
    states = (state(0), state(1), state(2))

    report = phase_operator_coupling_report(
        controller,
        states,
        reference_word=(),
    )
    residual = coupling_residual_phase_profile(report)
    energy = coupling_energy_phase_profile(report)
    transfer = gram_harmonic_transfer_report(
        residual,
        energy,
    )
    lagged = lagged_cross_response_profile(
        residual,
        lag=1,
    )
    orientation_support = exact_matrix_harmonic_support(
        lagged.orientation_tensors,
    )

    assert transfer.residual_only_indices == (3,)
    assert orientation_support.minimal_period == 2
    assert orientation_support.active_period_indices == (1,)
    assert orientation_support.lifted_clock_indices == (3,)
    assert (
        orientation_support.lifted_clock_indices
        == transfer.residual_only_indices
    )


def test_lagged_orientation_profile_is_phase_origin_equivariant():
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    law = RelationalPhaseLaw(
        (
            PhaseChannel("q2", 2, target=0),
            PhaseChannel("q3", 3, target=0),
        )
    )
    bindings = (
        PhaseOrderBinding(left, 0),
        PhaseOrderBinding(right, 1),
    )
    states = (state(0), state(1), state(2))

    controller = MatchedPhaseWordController(
        law,
        bindings,
    )
    report = phase_operator_coupling_report(
        controller,
        states,
        reference_word=(),
    )
    original = lagged_cross_response_profile(
        coupling_residual_phase_profile(report),
        lag=1,
    )

    for shift in (1, 2, 5):
        shifted_controller = MatchedPhaseWordController(
            law.shift_targets(-shift),
            bindings,
        )
        shifted_report = phase_operator_coupling_report(
            shifted_controller,
            states,
            reference_word=(),
        )
        shifted = lagged_cross_response_profile(
            coupling_residual_phase_profile(shifted_report),
            lag=1,
        )

        assert shifted.cross_period == original.cross_period
        assert shifted.symmetric_period == original.symmetric_period
        assert shifted.orientation_period == original.orientation_period
        assert (
            shifted.mean_orientation_frobenius_squared
            == original.mean_orientation_frobenius_squared
        )
        assert shifted.orientation_tensors == tuple(
            original.orientation_tensors[
                (phase + shift) % law.common_modulus
            ]
            for phase in range(law.common_modulus)
        )


def test_multi_lag_orientation_spectrum_resolves_parity_classes_exactly():
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    law = RelationalPhaseLaw(
        (
            PhaseChannel("q2", 2, target=0),
            PhaseChannel("q3", 3, target=0),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(left, 0),
            PhaseOrderBinding(right, 1),
        ),
    )
    report = phase_operator_coupling_report(
        controller,
        (state(0), state(1), state(2)),
        reference_word=(),
    )
    residual = coupling_residual_phase_profile(report)

    spectrum = multi_lag_orientation_spectrum(
        residual,
    )

    assert spectrum.clock_modulus == 6
    assert spectrum.active_lags == (1, 3, 5)
    assert spectrum.inactive_lags == (2, 4)
    assert spectrum.activity_by_lag == (
        False,
        True,
        False,
        True,
        False,
        True,
    )
    assert spectrum.activity_period == 2
    assert spectrum.mean_orientation_by_lag == (
        Fraction(0),
        Fraction(27, 2),
        Fraction(0),
        Fraction(27, 2),
        Fraction(0),
        Fraction(27, 2),
    )
    assert spectrum.mean_orientation_period == 2
    assert spectrum.orientation_family_period == 2
    assert spectrum.mean_lag_harmonic_support.minimal_period == 2
    assert spectrum.mean_lag_harmonic_support.lifted_clock_indices == (0, 3)

    for lag in spectrum.active_lags:
        assert spectrum.profile_for_lag(lag).orientation_period == 2
        assert (
            spectrum.profile_for_lag(lag).mean_orientation_frobenius_squared
            == Fraction(27, 2)
        )

    for lag in spectrum.inactive_lags:
        assert not spectrum.profile_for_lag(lag).has_directed_orientation
        assert (
            spectrum.profile_for_lag(lag).mean_orientation_frobenius_squared
            == 0
        )


def test_multi_lag_orientation_reverse_lag_identity_is_exact():
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    law = RelationalPhaseLaw(
        (
            PhaseChannel("q2", 2, target=0),
            PhaseChannel("q3", 3, target=0),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(left, 0),
            PhaseOrderBinding(right, 1),
        ),
    )
    report = phase_operator_coupling_report(
        controller,
        (state(0), state(1), state(2)),
        reference_word=(),
    )
    spectrum = multi_lag_orientation_spectrum(
        coupling_residual_phase_profile(report),
    )

    for lag in range(1, spectrum.clock_modulus):
        reverse_lag = (-lag) % spectrum.clock_modulus
        forward = spectrum.profile_for_lag(lag)
        reverse = spectrum.profile_for_lag(reverse_lag)

        assert (
            forward.mean_orientation_frobenius_squared
            == reverse.mean_orientation_frobenius_squared
        )

        for phase in range(spectrum.clock_modulus):
            expected = tuple(
                tuple(-value for value in row)
                for row in forward.orientation_tensors[
                    (phase - lag) % spectrum.clock_modulus
                ]
            )
            assert reverse.orientation_tensors[phase] == expected


def test_multi_lag_orientation_identity_control_is_fully_inactive():
    identity_a = Operator("A", lambda current: current)
    identity_b = Operator("B", lambda current: current)
    identity_c = Operator("C", lambda current: current)
    law = RelationalPhaseLaw(
        (
            PhaseChannel("p5", 2, target=1),
            PhaseChannel("p7", 3, target=1),
            PhaseChannel("p11", 5, target=2),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(identity_a, 0),
            PhaseOrderBinding(identity_b, 1),
            PhaseOrderBinding(identity_c, 2),
        ),
    )
    report = phase_operator_coupling_report(
        controller,
        (state(0),),
    )
    spectrum = multi_lag_orientation_spectrum(
        coupling_residual_phase_profile(report),
    )

    assert spectrum.active_lags == ()
    assert spectrum.inactive_lags == tuple(range(1, 30))
    assert spectrum.activity_period == 1
    assert spectrum.mean_orientation_period == 1
    assert spectrum.orientation_family_period == 1
    assert spectrum.mean_orientation_by_lag == (Fraction(0),) * 30
    assert spectrum.mean_lag_harmonic_support.zero_field
    assert spectrum.mean_lag_harmonic_support.minimal_period == 1


def test_multi_lag_orientation_can_strictly_compress_directed_residual_period():
    residual = CouplingResidualPhaseProfile(
        clock_modulus=3,
        state_count=1,
        phase_blocks=(
            ((0,),),
            ((1,),),
            ((2,),),
        ),
        minimal_period=3,
    )

    spectrum = multi_lag_orientation_spectrum(
        residual,
    )

    assert spectrum.active_lags == ()
    assert spectrum.inactive_lags == (1, 2)
    assert spectrum.activity_period == 1
    assert spectrum.mean_orientation_period == 1
    assert spectrum.orientation_family_period == 1
    assert residual.minimal_period == 3
    assert residual.minimal_period % spectrum.orientation_family_period == 0

    for profile in spectrum.profiles:
        assert not profile.has_directed_orientation
        assert profile.orientation_period == 1
        assert profile.mean_orientation_frobenius_squared == 0


def test_residual_relational_gram_is_invariant_under_common_left_orthogonal_frame():
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    law = RelationalPhaseLaw(
        (
            PhaseChannel("q2", 2, target=0),
            PhaseChannel("q3", 3, target=0),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(left, 0),
            PhaseOrderBinding(right, 1),
        ),
    )
    report = phase_operator_coupling_report(
        controller,
        (state(0), state(1), state(2)),
        reference_word=(),
    )
    residual = coupling_residual_phase_profile(report)
    original = residual_relational_gram_profile(residual)

    orthogonal = (
        (0, 1, 0),
        (1, 0, 0),
        (0, 0, -1),
    )
    transformed = left_transform_residual_profile(
        residual,
        orthogonal,
    )
    transformed_gram = residual_relational_gram_profile(
        transformed,
    )

    assert original.block_gram == transformed_gram.block_gram
    assert original.cross_blocks == transformed_gram.cross_blocks
    assert original.instantaneous_grams == transformed_gram.instantaneous_grams
    assert original.exact_rank == transformed_gram.exact_rank == 2


def test_residual_relational_gram_detects_temporal_order_beyond_instantaneous_energy():
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    law = RelationalPhaseLaw(
        (
            PhaseChannel("q2", 2, target=0),
            PhaseChannel("q3", 3, target=0),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(left, 0),
            PhaseOrderBinding(right, 1),
        ),
    )
    report = phase_operator_coupling_report(
        controller,
        (state(0), state(1), state(2)),
        reference_word=(),
    )
    residual = coupling_residual_phase_profile(report)
    original = residual_relational_gram_profile(residual)

    first = residual.phase_blocks[0]
    second = residual.phase_blocks[1]
    reordered = CouplingResidualPhaseProfile(
        clock_modulus=6,
        state_count=3,
        phase_blocks=(
            first,
            first,
            first,
            second,
            second,
            second,
        ),
        minimal_period=6,
    )
    reordered_gram = residual_relational_gram_profile(
        reordered,
    )

    assert original.instantaneous_grams == reordered_gram.instantaneous_grams
    assert original.block_gram != reordered_gram.block_gram
    assert original.exact_rank == reordered_gram.exact_rank == 2


def test_residual_relational_gram_contains_all_lagged_cross_responses_exactly():
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    law = RelationalPhaseLaw(
        (
            PhaseChannel("q2", 2, target=0),
            PhaseChannel("q3", 3, target=0),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(left, 0),
            PhaseOrderBinding(right, 1),
        ),
    )
    report = phase_operator_coupling_report(
        controller,
        (state(0), state(1), state(2)),
        reference_word=(),
    )
    residual = coupling_residual_phase_profile(report)
    relational = residual_relational_gram_profile(
        residual,
    )

    for lag in range(1, 6):
        lagged = lagged_cross_response_profile(
            residual,
            lag=lag,
        )
        for phase in range(6):
            assert lagged.cross_tensors[phase] == (
                relational.cross_blocks[phase][
                    (phase + lag) % 6
                ]
            )


def test_residual_relational_gram_is_phase_origin_equivariant():
    identity = Operator("I", lambda current: current)
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    law = RelationalPhaseLaw(
        (
            PhaseChannel("p5", 2, target=1),
            PhaseChannel("p7", 3, target=1),
            PhaseChannel("p11", 5, target=2),
        )
    )
    bindings = (
        PhaseOrderBinding(left, 0),
        PhaseOrderBinding(right, 1),
        PhaseOrderBinding(identity, 2),
    )
    states = (state(0), state(1), state(2))

    controller = MatchedPhaseWordController(
        law,
        bindings,
    )
    report = phase_operator_coupling_report(
        controller,
        states,
    )
    original = residual_relational_gram_profile(
        coupling_residual_phase_profile(report),
    )

    for shift in (1, 2, 7, 13):
        shifted_controller = MatchedPhaseWordController(
            law.shift_targets(-shift),
            bindings,
        )
        shifted_report = phase_operator_coupling_report(
            shifted_controller,
            states,
        )
        shifted = residual_relational_gram_profile(
            coupling_residual_phase_profile(
                shifted_report,
            )
        )

        phase_translation = phase_translation_matrix(
            law.common_modulus,
            shift,
        )
        block_translation = kronecker_product(
            phase_translation,
            identity_matrix(len(states)),
        )

        expected = matrix_multiply(
            matrix_multiply(
                block_translation,
                original.block_gram,
            ),
            transpose(block_translation),
        )

        assert shifted.block_gram == expected
        assert shifted.exact_rank == original.exact_rank


def test_residual_phase_kernel_recovers_period_two_scalar_relation():
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    law = RelationalPhaseLaw(
        (
            PhaseChannel("q2", 2, target=0),
            PhaseChannel("q3", 3, target=0),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(left, 0),
            PhaseOrderBinding(right, 1),
        ),
    )
    report = phase_operator_coupling_report(
        controller,
        (state(0), state(1), state(2)),
        reference_word=(),
    )
    residual = coupling_residual_phase_profile(report)
    kernel = residual_phase_kernel_profile(residual)

    assert kernel.exact_rank == 2
    assert kernel.lag_autocorrelation == (
        Fraction(6),
        Fraction(3),
        Fraction(6),
        Fraction(3),
        Fraction(6),
        Fraction(3),
    )
    assert kernel.lag_autocorrelation_period == 2
    assert kernel.lag_harmonic_support.minimal_period == 2
    assert kernel.lag_harmonic_support.lifted_clock_indices == (0, 3)
    assert (
        kernel.lag_harmonic_support.lifted_clock_indices
        == kernel.residual_harmonic_support.lifted_clock_indices
    )


def test_residual_phase_kernel_can_recover_period_when_orientation_is_zero():
    residual = CouplingResidualPhaseProfile(
        clock_modulus=3,
        state_count=1,
        phase_blocks=(
            ((0,),),
            ((1,),),
            ((2,),),
        ),
        minimal_period=3,
    )

    orientation = multi_lag_orientation_spectrum(residual)
    kernel = residual_phase_kernel_profile(residual)

    assert orientation.orientation_family_period == 1
    assert orientation.active_lags == ()

    assert kernel.lag_autocorrelation == (
        Fraction(5, 3),
        Fraction(2, 3),
        Fraction(2, 3),
    )
    assert kernel.lag_autocorrelation_period == 3
    assert kernel.lag_harmonic_support.minimal_period == 3
    assert kernel.lag_harmonic_support.mixing_component_size == 3
    assert (
        kernel.lag_harmonic_support.lifted_clock_indices
        == kernel.residual_harmonic_support.lifted_clock_indices
    )


def test_residual_phase_kernel_is_two_sided_orthogonal_invariant():
    residual = CouplingResidualPhaseProfile(
        clock_modulus=3,
        state_count=2,
        phase_blocks=(
            (
                (1, 2),
                (0, 1),
            ),
            (
                (0, 1),
                (1, -1),
            ),
            (
                (2, 0),
                (1, 1),
            ),
        ),
        minimal_period=3,
    )
    original = residual_phase_kernel_profile(residual)

    left_frame = (
        (0, 1),
        (-1, 0),
    )
    right_frame = (
        (0, -1),
        (1, 0),
    )

    transformed_blocks = tuple(
        matrix_multiply(
            matrix_multiply(
                left_frame,
                block,
            ),
            right_frame,
        )
        for block in residual.phase_blocks
    )
    transformed = CouplingResidualPhaseProfile(
        clock_modulus=3,
        state_count=2,
        phase_blocks=transformed_blocks,
        minimal_period=3,
    )
    transformed_kernel = residual_phase_kernel_profile(
        transformed,
    )

    assert transformed_kernel.kernel == original.kernel
    assert (
        transformed_kernel.lag_autocorrelation
        == original.lag_autocorrelation
    )
    assert transformed_kernel.exact_rank == original.exact_rank


def test_residual_phase_kernel_wiener_khinchin_support_exhaustive_small_scalar_fields():
    alphabet = (-1, 0, 1)

    for clock in range(1, 7):
        for values in product(alphabet, repeat=clock):
            field = tuple(
                ((value,),)
                for value in values
            )
            exact_support = exact_matrix_harmonic_support(
                field,
            )
            residual = CouplingResidualPhaseProfile(
                clock_modulus=clock,
                state_count=1,
                phase_blocks=field,
                minimal_period=exact_support.minimal_period,
            )
            kernel = residual_phase_kernel_profile(
                residual,
            )

            assert (
                kernel.lag_autocorrelation_period
                == exact_support.minimal_period
            )
            assert (
                kernel.lag_harmonic_support.lifted_clock_indices
                == exact_support.lifted_clock_indices
            )


def test_residual_phase_distance_is_reference_independent_and_recovers_behavior_classes():
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    law = RelationalPhaseLaw(
        (
            PhaseChannel("q2", 2, target=0),
            PhaseChannel("q3", 3, target=0),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(left, 0),
            PhaseOrderBinding(right, 1),
        ),
    )
    states = (state(0), state(1), state(2))

    default_report = phase_operator_coupling_report(
        controller,
        states,
    )
    empty_reference_report = phase_operator_coupling_report(
        controller,
        states,
        reference_word=(),
    )
    reversed_reference_report = phase_operator_coupling_report(
        controller,
        states,
        reference_word=(right, left),
    )

    profiles = tuple(
        residual_phase_distance_profile(
            coupling_residual_phase_profile(report)
        )
        for report in (
            default_report,
            empty_reference_report,
            reversed_reference_report,
        )
    )

    first = profiles[0]
    assert all(
        profile.squared_distances == first.squared_distances
        for profile in profiles[1:]
    )
    assert all(
        profile.tick_classes == first.tick_classes
        for profile in profiles[1:]
    )
    assert all(
        profile.behavioral_period == first.behavioral_period
        for profile in profiles[1:]
    )

    assert first.class_count == 2
    assert first.tick_classes == (0, 1, 0, 1, 0, 1)
    assert first.behavioral_period == 2
    assert first.lag_mean_squared_distance == (
        Fraction(0),
        Fraction(6),
        Fraction(0),
        Fraction(6),
        Fraction(0),
        Fraction(6),
    )
    assert first.lag_distance_period == 2
    assert first.lag_distance_harmonic_support.lifted_clock_indices == (0, 3)


def test_residual_phase_distance_identity_control_collapses_to_one_class():
    identity_a = Operator("A", lambda current: current)
    identity_b = Operator("B", lambda current: current)
    identity_c = Operator("C", lambda current: current)
    law = RelationalPhaseLaw(
        (
            PhaseChannel("p5", 2, target=1),
            PhaseChannel("p7", 3, target=1),
            PhaseChannel("p11", 5, target=2),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(identity_a, 0),
            PhaseOrderBinding(identity_b, 1),
            PhaseOrderBinding(identity_c, 2),
        ),
    )

    report = phase_operator_coupling_report(
        controller,
        (state(0),),
    )
    profile = residual_phase_distance_profile(
        coupling_residual_phase_profile(report)
    )

    assert profile.class_count == 1
    assert profile.behavioral_period == 1
    assert profile.lag_distance_period == 1
    assert profile.lag_distance_harmonic_support.zero_field
    assert profile.tick_classes == (0,) * law.common_modulus
    assert all(
        value == 0
        for row in profile.squared_distances
        for value in row
    )


def test_residual_phase_distance_matches_kernel_autocorrelation_identity():
    residual = CouplingResidualPhaseProfile(
        clock_modulus=3,
        state_count=1,
        phase_blocks=(
            ((0,),),
            ((1,),),
            ((2,),),
        ),
        minimal_period=3,
    )

    distance = residual_phase_distance_profile(residual)
    kernel = residual_phase_kernel_profile(residual)

    assert distance.behavioral_period == 3
    assert distance.class_count == 3
    assert distance.tick_classes == (0, 1, 2)
    assert distance.lag_mean_squared_distance == (
        Fraction(0),
        Fraction(2),
        Fraction(2),
    )
    assert distance.lag_distance_period == 3
    assert distance.lag_distance_harmonic_support.lifted_clock_indices == (0, 1, 2)
    assert distance.lag_mean_squared_distance == tuple(
        2 * (
            kernel.lag_autocorrelation[0]
            - kernel.lag_autocorrelation[lag]
        )
        for lag in range(3)
    )


def test_centered_residual_geometry_is_reference_free_and_rank_one_on_two_classes():
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    law = RelationalPhaseLaw(
        (
            PhaseChannel("q2", 2, target=0),
            PhaseChannel("q3", 3, target=0),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(left, 0),
            PhaseOrderBinding(right, 1),
        ),
    )
    states = (state(0), state(1), state(2))

    reports = (
        phase_operator_coupling_report(
            controller,
            states,
        ),
        phase_operator_coupling_report(
            controller,
            states,
            reference_word=(),
        ),
        phase_operator_coupling_report(
            controller,
            states,
            reference_word=(right, left),
        ),
    )
    geometries = tuple(
        residual_centered_geometry_profile(
            coupling_residual_phase_profile(report)
        )
        for report in reports
    )

    first = geometries[0]
    assert all(
        geometry.centered_gram == first.centered_gram
        for geometry in geometries[1:]
    )
    assert all(
        geometry.exact_affine_rank == first.exact_affine_rank
        for geometry in geometries[1:]
    )

    assert first.exact_affine_rank == 1
    assert first.squared_radii == (Fraction(3, 2),) * 6
    assert first.mean_squared_radius == Fraction(3, 2)
    assert first.centered_harmonic_support.lifted_clock_indices == (3,)
    assert first.centered_harmonic_support.minimal_period == 2

    expected = tuple(
        tuple(
            Fraction(3, 2)
            if left_tick % 2 == right_tick % 2
            else Fraction(-3, 2)
            for right_tick in range(6)
        )
        for left_tick in range(6)
    )
    assert first.centered_gram == expected


def test_centered_residual_geometry_reconstructs_squared_distances_exactly():
    residual = CouplingResidualPhaseProfile(
        clock_modulus=3,
        state_count=1,
        phase_blocks=(
            ((0,),),
            ((1,),),
            ((2,),),
        ),
        minimal_period=3,
    )

    distance = residual_phase_distance_profile(residual)
    geometry = residual_centered_geometry_profile(residual)

    assert geometry.exact_affine_rank == 1
    assert geometry.centered_gram == (
        (Fraction(1), Fraction(0), Fraction(-1)),
        (Fraction(0), Fraction(0), Fraction(0)),
        (Fraction(-1), Fraction(0), Fraction(1)),
    )
    assert geometry.squared_radii == (
        Fraction(1),
        Fraction(0),
        Fraction(1),
    )
    assert geometry.mean_squared_radius == Fraction(2, 3)
    assert geometry.centered_harmonic_support.lifted_clock_indices == (1, 2)
    assert geometry.centered_harmonic_support.minimal_period == 3

    reconstructed = tuple(
        tuple(
            geometry.centered_gram[left][left]
            + geometry.centered_gram[right][right]
            - 2 * geometry.centered_gram[left][right]
            for right in range(3)
        )
        for left in range(3)
    )
    assert reconstructed == distance.squared_distances


def test_centered_residual_geometry_collapses_constant_behavior_to_rank_zero():
    residual = CouplingResidualPhaseProfile(
        clock_modulus=4,
        state_count=2,
        phase_blocks=(
            (
                (1, 0),
                (0, 1),
            ),
        ) * 4,
        minimal_period=1,
    )

    geometry = residual_centered_geometry_profile(residual)

    assert geometry.exact_affine_rank == 0
    assert geometry.squared_radii == (Fraction(0),) * 4
    assert geometry.mean_squared_radius == 0
    assert geometry.centered_harmonic_support.zero_field
    assert geometry.centered_harmonic_support.minimal_period == 1
    assert all(
        value == 0
        for row in geometry.centered_gram
        for value in row
    )


def test_reference_free_dynamic_support_removes_only_residual_dc_mode():
    alphabet = (-1, 0, 1)

    for clock in range(1, 7):
        for values in product(alphabet, repeat=clock):
            field = tuple(
                ((value,),)
                for value in values
            )
            residual_support = exact_matrix_harmonic_support(
                field,
            )
            residual = CouplingResidualPhaseProfile(
                clock_modulus=clock,
                state_count=1,
                phase_blocks=field,
                minimal_period=residual_support.minimal_period,
            )
            distance = residual_phase_distance_profile(
                residual,
            )
            centered = residual_centered_geometry_profile(
                residual,
            )

            expected_centered = tuple(
                harmonic
                for harmonic in residual_support.lifted_clock_indices
                if harmonic != 0
            )
            assert (
                centered.centered_harmonic_support.lifted_clock_indices
                == expected_centered
            )

            expected_distance = (
                ()
                if residual_support.minimal_period == 1
                else tuple(
                    sorted(
                        {
                            0,
                            *expected_centered,
                        }
                    )
                )
            )
            assert (
                distance.lag_distance_harmonic_support.lifted_clock_indices
                == expected_distance
            )
            assert (
                distance.lag_distance_period
                == residual_support.minimal_period
            )


def test_lag_autocorrelation_is_not_a_complete_orbit_invariant():
    first_values = (-1, -1, 0, 0, 0, 1)
    second_values = (-1, 0, -1, 0, 1, 0)

    first = CouplingResidualPhaseProfile(
        clock_modulus=6,
        state_count=1,
        phase_blocks=tuple(((value,),) for value in first_values),
        minimal_period=6,
    )
    second = CouplingResidualPhaseProfile(
        clock_modulus=6,
        state_count=1,
        phase_blocks=tuple(((value,),) for value in second_values),
        minimal_period=6,
    )

    first_kernel = residual_phase_kernel_profile(first)
    second_kernel = residual_phase_kernel_profile(second)
    first_distance = residual_phase_distance_profile(first)
    second_distance = residual_phase_distance_profile(second)

    assert first_kernel.lag_autocorrelation == second_kernel.lag_autocorrelation
    assert first_kernel.lag_autocorrelation == (
        Fraction(1, 2),
        Fraction(0),
        Fraction(-1, 6),
        Fraction(0),
        Fraction(-1, 6),
        Fraction(0),
    )
    assert (
        first_kernel.lag_harmonic_support.lifted_clock_indices
        == second_kernel.lag_harmonic_support.lifted_clock_indices
    )
    assert first_kernel.lag_autocorrelation_period == 6
    assert second_kernel.lag_autocorrelation_period == 6

    first_orbit = set()
    for shift in range(6):
        shifted = first_values[shift:] + first_values[:shift]
        reversed_shifted = tuple(reversed(shifted))
        first_orbit.add(tuple(shifted))
        first_orbit.add(reversed_shifted)
        first_orbit.add(tuple(-value for value in shifted))
        first_orbit.add(tuple(-value for value in reversed_shifted))

    assert second_values not in first_orbit
    assert first_kernel.kernel != second_kernel.kernel
    assert first_distance.squared_distances != second_distance.squared_distances


def test_residual_information_hierarchy_cross_checks_orientation_control():
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    law = RelationalPhaseLaw(
        (
            PhaseChannel("q2", 2, target=0),
            PhaseChannel("q3", 3, target=0),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(left, 0),
            PhaseOrderBinding(right, 1),
        ),
    )
    report = phase_operator_coupling_report(
        controller,
        (state(0), state(1), state(2)),
        reference_word=(),
    )
    residual = coupling_residual_phase_profile(report)

    hierarchy = residual_information_hierarchy_report(
        residual,
    )

    assert hierarchy.residual_period == 2
    assert hierarchy.relational_gram.exact_rank == 2
    assert hierarchy.phase_kernel.exact_rank == 2
    assert hierarchy.centered_geometry.exact_affine_rank == 1
    assert hierarchy.phase_distance.behavioral_period == 2
    assert hierarchy.phase_distance.class_count == 2
    assert hierarchy.orientation_spectrum is not None
    assert hierarchy.orientation_spectrum.orientation_family_period == 2


def test_residual_information_hierarchy_keeps_period_when_orientation_collapses():
    residual = CouplingResidualPhaseProfile(
        clock_modulus=3,
        state_count=1,
        phase_blocks=(
            ((0,),),
            ((1,),),
            ((2,),),
        ),
        minimal_period=3,
    )

    hierarchy = residual_information_hierarchy_report(
        residual,
    )

    assert hierarchy.residual_period == 3
    assert hierarchy.relational_gram.exact_rank == 1
    assert hierarchy.phase_kernel.exact_rank == 1
    assert hierarchy.centered_geometry.exact_affine_rank == 1
    assert hierarchy.phase_distance.behavioral_period == 3
    assert hierarchy.orientation_spectrum is not None
    assert hierarchy.orientation_spectrum.orientation_family_period == 1
    assert hierarchy.orientation_spectrum.active_lags == ()


def test_residual_information_hierarchy_handles_single_tick_without_lag_layer():
    residual = CouplingResidualPhaseProfile(
        clock_modulus=1,
        state_count=1,
        phase_blocks=(
            ((2,),),
        ),
        minimal_period=1,
    )

    hierarchy = residual_information_hierarchy_report(
        residual,
    )

    assert hierarchy.residual_period == 1
    assert hierarchy.relational_gram.exact_rank == 1
    assert hierarchy.phase_kernel.exact_rank == 1
    assert hierarchy.centered_geometry.exact_affine_rank == 0
    assert hierarchy.phase_distance.class_count == 1
    assert hierarchy.orientation_spectrum is None


def test_reference_free_behavior_quotient_matches_word_graph_behavior_partition():
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    law = RelationalPhaseLaw(
        (
            PhaseChannel("q2", 2, target=0),
            PhaseChannel("q3", 3, target=0),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(left, 0),
            PhaseOrderBinding(right, 1),
        ),
    )
    states = (state(0), state(1), state(2))

    word_quotient = quotient_phase_word_graph_by_behavior(
        controller,
        states,
    )
    report = phase_operator_coupling_report(
        controller,
        states,
        reference_word=(),
    )
    distance_quotient = reference_free_behavior_quotient(
        coupling_residual_phase_profile(report)
    )

    assert distance_quotient.class_count == word_quotient.class_count == 2
    assert distance_quotient.behavioral_period == word_quotient.behavioral_period == 2

    class_map = {}
    for distance_class, word_class in zip(
        distance_quotient.tick_classes,
        word_quotient.tick_classes,
    ):
        if distance_class in class_map:
            assert class_map[distance_class] == word_class
        else:
            class_map[distance_class] = word_class

    assert len(class_map) == distance_quotient.class_count
    assert len(set(class_map.values())) == word_quotient.class_count

    distance_class_stats = {
        class_map[item.class_id]: (item.count, item.mass)
        for item in distance_quotient.classes
    }
    word_class_stats = {
        item.class_id: (item.count, item.mass)
        for item in word_quotient.classes
    }
    assert distance_class_stats == word_class_stats

    distance_edges = {
        (
            class_map[item.source_class],
            class_map[item.target_class],
        ): (item.count, item.mass)
        for item in distance_quotient.edges
    }
    word_edges = {
        (item.source_class, item.target_class): (item.count, item.mass)
        for item in word_quotient.edges
    }
    assert distance_edges == word_edges


def test_reference_free_behavior_quotient_is_reference_word_independent():
    left = permutation_operator("A", {0: 1, 1: 0, 2: 2})
    right = permutation_operator("B", {0: 0, 1: 2, 2: 1})
    law = RelationalPhaseLaw(
        (
            PhaseChannel("q2", 2, target=0),
            PhaseChannel("q3", 3, target=0),
        )
    )
    controller = MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(left, 0),
            PhaseOrderBinding(right, 1),
        ),
    )
    states = (state(0), state(1), state(2))

    quotients = tuple(
        reference_free_behavior_quotient(
            coupling_residual_phase_profile(
                phase_operator_coupling_report(
                    controller,
                    states,
                    reference_word=reference_word,
                )
            )
        )
        for reference_word in (
            (),
            (left, right),
            (right, left),
        )
    )

    first = quotients[0]
    assert all(
        quotient == first
        for quotient in quotients[1:]
    )


def test_reference_free_behavior_quotient_distinguishes_homometric_lag_orbits():
    first_values = (-1, -1, 0, 0, 0, 1)
    second_values = (-1, 0, -1, 0, 1, 0)

    first = CouplingResidualPhaseProfile(
        clock_modulus=6,
        state_count=1,
        phase_blocks=tuple(((value,),) for value in first_values),
        minimal_period=6,
    )
    second = CouplingResidualPhaseProfile(
        clock_modulus=6,
        state_count=1,
        phase_blocks=tuple(((value,),) for value in second_values),
        minimal_period=6,
    )

    first_kernel = residual_phase_kernel_profile(first)
    second_kernel = residual_phase_kernel_profile(second)
    assert first_kernel.lag_autocorrelation == second_kernel.lag_autocorrelation

    first_quotient = reference_free_behavior_quotient(first)
    second_quotient = reference_free_behavior_quotient(second)

    assert first_quotient.class_count == second_quotient.class_count == 3
    assert first_quotient.tick_classes != second_quotient.tick_classes
    assert first_quotient.edges != second_quotient.edges
