from fractions import Fraction

from biontology.control import (
    MatchedPhaseWordController,
    PhaseOrderBinding,
)
from biontology.core import Operator, RelationalState
from biontology.cymatics import (
    build_fractal_orbital_cymatic_operator,
    commutator_residual,
    cymatic_response_tensor,
    identity_matrix,
    kronecker_product,
    matrix_multiply,
    matrix_vector,
    operator_response_tensor,
    orbital_closure_residual,
    phase_coherence_scalar,
    phase_operator_coupling_report,
    phase_shift_matrix,
    quadratic_form,
    refinement_defect,
    refinement_detail,
    refinement_detail_matrix,
    refinement_projection,
    refinement_projection_matrix,
    refinement_pullback,
    refinement_pullback_matrix,
    refinement_strain_tensor,
    transport_laplacian,
    transpose,
)
from biontology.phase import PhaseChannel, RelationalPhaseLaw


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
