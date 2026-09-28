from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from math import cos, gcd, isfinite, lcm, pi, sin, sqrt
from typing import Sequence

from .control import MatchedPhaseWordController
from .core import Operator, RelationalState, apply_word, structural_signature
from .phase import PhaseObservation, RelationalPhaseLaw

Scalar = int | float | complex | Fraction
Matrix = tuple[tuple[Scalar, ...], ...]


def _require_square(matrix: Sequence[Sequence[Scalar]], *, name: str = "matrix") -> int:
    n = len(matrix)
    if any(len(row) != n for row in matrix):
        raise ValueError(f"{name} must be square")
    return n


def identity_matrix(size: int) -> Matrix:
    if size < 0:
        raise ValueError("matrix size must be non-negative")
    return tuple(
        tuple(1 if i == j else 0 for j in range(size))
        for i in range(size)
    )


def transpose(matrix: Sequence[Sequence[Scalar]]) -> Matrix:
    if not matrix:
        return ()
    width = len(matrix[0])
    if any(len(row) != width for row in matrix):
        raise ValueError("matrix rows must have equal length")
    return tuple(
        tuple(matrix[i][j] for i in range(len(matrix)))
        for j in range(width)
    )


def matrix_multiply(
    left: Sequence[Sequence[Scalar]],
    right: Sequence[Sequence[Scalar]],
) -> Matrix:
    if not left or not right:
        if left or right:
            raise ValueError("empty and non-empty matrices cannot be multiplied")
        return ()
    left_width = len(left[0])
    if any(len(row) != left_width for row in left):
        raise ValueError("left matrix rows must have equal length")
    right_width = len(right[0])
    if any(len(row) != right_width for row in right):
        raise ValueError("right matrix rows must have equal length")
    if left_width != len(right):
        raise ValueError("matrix dimensions do not align")
    return tuple(
        tuple(
            sum(left[i][k] * right[k][j] for k in range(left_width))
            for j in range(right_width)
        )
        for i in range(len(left))
    )


def matrix_subtract(
    left: Sequence[Sequence[Scalar]],
    right: Sequence[Sequence[Scalar]],
) -> Matrix:
    if len(left) != len(right) or any(
        len(a) != len(b) for a, b in zip(left, right)
    ):
        raise ValueError("matrix shapes must match")
    return tuple(
        tuple(a - b for a, b in zip(lrow, rrow))
        for lrow, rrow in zip(left, right)
    )



def matrix_add(
    left: Sequence[Sequence[Scalar]],
    right: Sequence[Sequence[Scalar]],
) -> Matrix:
    if len(left) != len(right) or any(
        len(a) != len(b) for a, b in zip(left, right)
    ):
        raise ValueError("matrix shapes must match")
    return tuple(
        tuple(a + b for a, b in zip(lrow, rrow))
        for lrow, rrow in zip(left, right)
    )


def matrix_scale(
    coefficient: Scalar,
    matrix: Sequence[Sequence[Scalar]],
) -> Matrix:
    return tuple(
        tuple(coefficient * value for value in row)
        for row in matrix
    )


def kronecker_product(
    left: Sequence[Sequence[Scalar]],
    right: Sequence[Sequence[Scalar]],
) -> Matrix:
    if not left or not right:
        return ()
    left_width = len(left[0])
    right_width = len(right[0])
    if any(len(row) != left_width for row in left):
        raise ValueError("left matrix rows must have equal length")
    if any(len(row) != right_width for row in right):
        raise ValueError("right matrix rows must have equal length")
    rows: list[tuple[Scalar, ...]] = []
    for left_row in left:
        for right_row in right:
            rows.append(
                tuple(
                    left_value * right_value
                    for left_value in left_row
                    for right_value in right_row
                )
            )
    return tuple(rows)


def phase_shift_matrix(modulus: int) -> Matrix:
    if modulus <= 0:
        raise ValueError("phase modulus must be positive")
    return tuple(
        tuple(
            1 if j == (i + 1) % modulus else 0
            for j in range(modulus)
        )
        for i in range(modulus)
    )


def phase_translation_matrix(
    modulus: int,
    steps: int,
) -> Matrix:
    """Permutation matrix for translation t -> t + steps on Z/modulus Z."""

    if modulus <= 0:
        raise ValueError("phase modulus must be positive")
    shift = int(steps) % modulus
    return tuple(
        tuple(
            1 if j == (i + shift) % modulus else 0
            for j in range(modulus)
        )
        for i in range(modulus)
    )


def _state_index(
    states: Sequence[RelationalState],
) -> tuple[tuple[RelationalState, ...], dict[object, int]]:
    frozen = tuple(states)
    if not frozen:
        raise ValueError("at least one validation state is required")
    index: dict[object, int] = {}
    for i, state in enumerate(frozen):
        key = structural_signature(state)
        if key in index:
            raise ValueError(
                "validation states must have unique structural signatures"
            )
        index[key] = i
    return frozen, index


def fixed_word_transition_matrix(
    states: Sequence[RelationalState],
    word: Sequence[Operator],
) -> Matrix:
    frozen, index = _state_index(states)
    frozen_word = tuple(word)
    matrix = [[0 for _ in frozen] for _ in frozen]

    for state_index, state in enumerate(frozen):
        target = structural_signature(apply_word(state, frozen_word))
        if target not in index:
            raise ValueError(
                "operator word leaves declared validation domain"
            )
        matrix[state_index][index[target]] = 1

    return tuple(tuple(row) for row in matrix)


def joint_phase_operator_transition_matrix(
    controller: MatchedPhaseWordController,
    states: Sequence[RelationalState],
) -> Matrix:
    frozen, index = _state_index(states)
    clock = controller.law.common_modulus
    size = len(frozen) * clock
    matrix = [[0 for _ in range(size)] for _ in range(size)]

    for state_index, state in enumerate(frozen):
        for tick in range(clock):
            observation = controller.law.observe(tick)
            word = controller.ordered_word(observation)
            target = structural_signature(apply_word(state, word))
            if target not in index:
                raise ValueError(
                    "phase-controlled word leaves declared validation domain"
                )
            source_index = state_index * clock + tick
            target_index = (
                index[target] * clock + ((tick + 1) % clock)
            )
            matrix[source_index][target_index] = 1

    return tuple(tuple(row) for row in matrix)


def transport_laplacian(
    transition: Sequence[Sequence[Scalar]],
) -> Matrix:
    size = _require_square(transition, name="transition")
    identity = identity_matrix(size)
    defect = matrix_subtract(identity, transition)
    return matrix_multiply(transpose(defect), defect)


def quadratic_form(
    matrix: Sequence[Sequence[Scalar]],
    vector: Sequence[Scalar],
) -> Scalar:
    size = _require_square(matrix)
    if len(vector) != size:
        raise ValueError("vector length must match matrix size")
    return sum(
        vector[i]
        * sum(matrix[i][j] * vector[j] for j in range(size))
        for i in range(size)
    )


@dataclass(frozen=True, slots=True)
class PhaseOperatorCouplingReport:
    clock_modulus: int
    state_count: int
    joint_transition: Matrix
    separable_transition: Matrix
    residual: Matrix
    frobenius_squared: int
    coupled_transition_fraction: Fraction

    @property
    def separable(self) -> bool:
        return self.frobenius_squared == 0


def phase_operator_coupling_report(
    controller: MatchedPhaseWordController,
    states: Sequence[RelationalState],
    *,
    reference_word: Sequence[Operator] | None = None,
) -> PhaseOperatorCouplingReport:
    frozen = tuple(states)
    joint = joint_phase_operator_transition_matrix(
        controller,
        frozen,
    )
    orbit = fixed_word_transition_matrix(
        frozen,
        controller.frozen_word
        if reference_word is None
        else tuple(reference_word),
    )
    phase = phase_shift_matrix(controller.law.common_modulus)
    separable = kronecker_product(orbit, phase)
    residual = matrix_subtract(joint, separable)

    frobenius_squared = sum(
        int(abs(value) ** 2)
        for row in residual
        for value in row
    )
    total = len(joint)
    coupled_transition_fraction = (
        Fraction(frobenius_squared, 2 * total)
        if total
        else Fraction(0, 1)
    )

    return PhaseOperatorCouplingReport(
        clock_modulus=controller.law.common_modulus,
        state_count=len(frozen),
        joint_transition=joint,
        separable_transition=separable,
        residual=residual,
        frobenius_squared=frobenius_squared,
        coupled_transition_fraction=coupled_transition_fraction,
    )


def phase_coherence_scalar(
    law: RelationalPhaseLaw,
    observation: PhaseObservation,
) -> float:
    if len(law.channels) != len(observation.signature):
        raise ValueError(
            "observation signature does not match phase law"
        )
    denominator = sum(
        abs(float(channel.weight))
        for channel in law.channels
    )
    if denominator == 0.0:
        raise ValueError(
            "phase coherence requires at least one non-zero channel weight"
        )

    z = 0j
    for channel, observed in zip(
        law.channels,
        observation.signature,
    ):
        delta = observed.fraction - channel.target_phase.fraction
        theta = 2.0 * pi * float(delta)
        z += (
            float(channel.weight)
            * complex(cos(theta), sin(theta))
        )

    value = abs(z) ** 2 / (denominator ** 2)
    if not isfinite(value):
        raise ValueError("phase coherence became non-finite")
    return min(1.0, max(0.0, value))


def _check_refinement(
    coarse_modulus: int,
    fine_modulus: int,
) -> int:
    if coarse_modulus <= 0 or fine_modulus <= 0:
        raise ValueError("refinement moduli must be positive")
    if fine_modulus % coarse_modulus != 0:
        raise ValueError(
            "fine modulus must be an integer refinement of coarse modulus"
        )
    return fine_modulus // coarse_modulus



def refinement_pullback_matrix(
    coarse_modulus: int,
    fine_modulus: int,
) -> Matrix:
    _check_refinement(coarse_modulus, fine_modulus)
    return tuple(
        tuple(
            1 if coarse == fine % coarse_modulus else 0
            for coarse in range(coarse_modulus)
        )
        for fine in range(fine_modulus)
    )


def refinement_projection_matrix(
    coarse_modulus: int,
    fine_modulus: int,
) -> Matrix:
    branching = _check_refinement(
        coarse_modulus,
        fine_modulus,
    )
    weight = Fraction(1, branching)
    return tuple(
        tuple(
            weight if fine % coarse_modulus == coarse else 0
            for fine in range(fine_modulus)
        )
        for coarse in range(coarse_modulus)
    )


def refinement_detail_matrix(
    coarse_modulus: int,
    fine_modulus: int,
) -> Matrix:
    pullback = refinement_pullback_matrix(
        coarse_modulus,
        fine_modulus,
    )
    projection = refinement_projection_matrix(
        coarse_modulus,
        fine_modulus,
    )
    projector = matrix_multiply(
        pullback,
        projection,
    )
    return matrix_subtract(
        identity_matrix(fine_modulus),
        projector,
    )


def refinement_laplacian(
    coarse_modulus: int,
    fine_modulus: int,
) -> Matrix:
    detail = refinement_detail_matrix(
        coarse_modulus,
        fine_modulus,
    )
    return matrix_multiply(
        transpose(detail),
        detail,
    )


def refinement_pullback(
    values: Sequence[Scalar],
    *,
    fine_modulus: int,
) -> tuple[Scalar, ...]:
    coarse_modulus = len(values)
    _check_refinement(coarse_modulus, fine_modulus)
    return tuple(
        values[tick % coarse_modulus]
        for tick in range(fine_modulus)
    )


def refinement_projection(
    values: Sequence[Scalar],
    *,
    coarse_modulus: int,
) -> tuple[Scalar, ...]:
    fine_modulus = len(values)
    branching = _check_refinement(
        coarse_modulus,
        fine_modulus,
    )
    return tuple(
        sum(
            values[residue + k * coarse_modulus]
            for k in range(branching)
        )
        / branching
        for residue in range(coarse_modulus)
    )


def refinement_detail(
    values: Sequence[Scalar],
    *,
    coarse_modulus: int,
) -> tuple[Scalar, ...]:
    projected = refinement_projection(
        values,
        coarse_modulus=coarse_modulus,
    )
    lifted = refinement_pullback(
        projected,
        fine_modulus=len(values),
    )
    return tuple(
        value - base
        for value, base in zip(values, lifted)
    )


def squared_norm(values: Sequence[Scalar]) -> float:
    return float(
        sum(abs(value) ** 2 for value in values)
    )


def normalized_residual(
    left: Sequence[Scalar],
    right: Sequence[Scalar],
    *,
    reference: Sequence[Scalar] | None = None,
) -> float:
    if len(left) != len(right):
        raise ValueError(
            "residual vectors must have equal length"
        )
    ref = tuple(
        left if reference is None else reference
    )
    if len(ref) != len(left):
        raise ValueError(
            "reference vector length must match residual vectors"
        )
    denominator = squared_norm(ref)
    if denominator <= 0.0:
        raise ValueError(
            "residual reference must have non-zero norm"
        )

    return squared_norm(
        tuple(
            left_value - right_value
            for left_value, right_value
            in zip(left, right)
        )
    ) / denominator


def refinement_defect(
    values: Sequence[Scalar],
    *,
    coarse_modulus: int,
) -> float:
    detail = refinement_detail(
        values,
        coarse_modulus=coarse_modulus,
    )
    denominator = squared_norm(values)
    if denominator <= 0.0:
        raise ValueError(
            "refinement defect requires a non-zero fine state"
        )
    return squared_norm(detail) / denominator


def matrix_vector(
    matrix: Sequence[Sequence[Scalar]],
    vector: Sequence[Scalar],
) -> tuple[Scalar, ...]:
    if not matrix:
        if vector:
            raise ValueError(
                "empty matrix cannot act on non-empty vector"
            )
        return ()

    width = len(matrix[0])
    if any(len(row) != width for row in matrix):
        raise ValueError(
            "matrix rows must have equal length"
        )
    if width != len(vector):
        raise ValueError(
            "matrix width must match vector length"
        )

    return tuple(
        sum(
            value * vector[j]
            for j, value in enumerate(row)
        )
        for row in matrix
    )


def orbital_closure_residual(
    orbit: Sequence[Sequence[Scalar]],
    state: Sequence[Scalar],
) -> float:
    transported = matrix_vector(orbit, state)
    return normalized_residual(
        transported,
        state,
        reference=state,
    )


def commutator_residual(
    left: Sequence[Sequence[Scalar]],
    right: Sequence[Sequence[Scalar]],
    state: Sequence[Scalar],
) -> float:
    left_right = matrix_vector(
        left,
        matrix_vector(right, state),
    )
    right_left = matrix_vector(
        right,
        matrix_vector(left, state),
    )
    return normalized_residual(
        left_right,
        right_left,
        reference=state,
    )


@dataclass(frozen=True, slots=True)
class CymaticResponseTensor:
    hermitian: tuple[tuple[complex, ...], ...]
    directional: tuple[tuple[float, ...], ...]
    orientation: tuple[tuple[float, ...], ...]


def cymatic_response_tensor(
    directional_derivatives: Sequence[
        Sequence[complex | float | int]
    ],
    *,
    weights: Sequence[float | int | Fraction] | None = None,
) -> CymaticResponseTensor:
    directions = tuple(
        tuple(complex(value) for value in row)
        for row in directional_derivatives
    )
    if not directions:
        raise ValueError(
            "at least one directional derivative is required"
        )

    component_count = len(directions[0])
    if component_count == 0 or any(
        len(row) != component_count
        for row in directions
    ):
        raise ValueError(
            "directional derivatives must have one common "
            "non-zero component count"
        )

    if weights is None:
        resolved_weights = (1.0,) * component_count
    else:
        if len(weights) != component_count:
            raise ValueError(
                "weights must match derivative component count"
            )
        resolved_weights = tuple(
            float(value)
            for value in weights
        )
        if any(
            (not isfinite(value)) or value < 0.0
            for value in resolved_weights
        ):
            raise ValueError(
                "response tensor weights must be finite "
                "and non-negative"
            )

    hermitian = tuple(
        tuple(
            sum(
                resolved_weights[component]
                * directions[i][component].conjugate()
                * directions[j][component]
                for component in range(component_count)
            )
            for j in range(len(directions))
        )
        for i in range(len(directions))
    )
    directional = tuple(
        tuple(float(value.real) for value in row)
        for row in hermitian
    )
    orientation = tuple(
        tuple(float(value.imag) for value in row)
        for row in hermitian
    )

    return CymaticResponseTensor(
        hermitian=hermitian,
        directional=directional,
        orientation=orientation,
    )


def operator_response_tensor(
    operators: Sequence[Sequence[Sequence[Scalar]]],
    state: Sequence[Scalar],
) -> CymaticResponseTensor:
    psi = tuple(state)
    if not psi:
        raise ValueError(
            "operator-response state must be non-empty"
        )

    deltas: list[tuple[complex, ...]] = []
    for operator in operators:
        acted = matrix_vector(operator, psi)
        if len(acted) != len(psi):
            raise ValueError(
                "operator must preserve state dimension"
            )
        deltas.append(
            tuple(
                complex(after - before)
                for after, before in zip(acted, psi)
            )
        )

    return cymatic_response_tensor(deltas)


def refinement_strain_tensor(
    fine_directional: Sequence[Sequence[Scalar]],
    coarse_directional: Sequence[Sequence[Scalar]],
) -> Matrix:
    return matrix_subtract(
        fine_directional,
        coarse_directional,
    )


@dataclass(frozen=True, slots=True)
class FractalOrbitalCymaticOperator:
    matrix: Matrix
    orbital_component: Matrix
    phase_component: Matrix
    scale_component: Matrix
    coupling_component: Matrix
    alpha: float
    beta: float
    gamma: float
    eta: float
    coarse_modulus: int | None
    fine_modulus: int


def build_fractal_orbital_cymatic_operator(
    controller: MatchedPhaseWordController,
    states: Sequence[RelationalState],
    *,
    reference_word: Sequence[Operator] | None = None,
    coarse_modulus: int | None = None,
    alpha: float = 1.0,
    beta: float = 1.0,
    gamma: float = 0.0,
    eta: float = 1.0,
) -> FractalOrbitalCymaticOperator:
    coefficients = tuple(
        float(value)
        for value in (alpha, beta, gamma, eta)
    )
    if any(
        (not isfinite(value)) or value < 0.0
        for value in coefficients
    ):
        raise ValueError(
            "cymatic operator coefficients must be finite "
            "and non-negative"
        )

    frozen = tuple(states)
    _state_index(frozen)
    fine_modulus = controller.law.common_modulus
    state_count = len(frozen)

    orbit_transition = fixed_word_transition_matrix(
        frozen,
        controller.frozen_word
        if reference_word is None
        else tuple(reference_word),
    )
    orbit_laplacian = transport_laplacian(
        orbit_transition
    )
    phase_laplacian = transport_laplacian(
        phase_shift_matrix(fine_modulus)
    )

    orbital_component = kronecker_product(
        orbit_laplacian,
        identity_matrix(fine_modulus),
    )
    phase_component = kronecker_product(
        identity_matrix(state_count),
        phase_laplacian,
    )

    if coarse_modulus is None:
        if gamma != 0.0:
            raise ValueError(
                "non-zero gamma requires an explicit "
                "coarse_modulus"
            )
        scale_component = tuple(
            tuple(
                0
                for _ in range(
                    state_count * fine_modulus
                )
            )
            for _ in range(
                state_count * fine_modulus
            )
        )
    else:
        local_scale = refinement_laplacian(
            coarse_modulus,
            fine_modulus,
        )
        scale_component = kronecker_product(
            identity_matrix(state_count),
            local_scale,
        )

    coupling = phase_operator_coupling_report(
        controller,
        frozen,
        reference_word=reference_word,
    )
    coupling_component = matrix_multiply(
        transpose(coupling.residual),
        coupling.residual,
    )

    matrix = matrix_add(
        matrix_add(
            matrix_scale(
                alpha,
                orbital_component,
            ),
            matrix_scale(
                beta,
                phase_component,
            ),
        ),
        matrix_add(
            matrix_scale(
                gamma,
                scale_component,
            ),
            matrix_scale(
                eta,
                coupling_component,
            ),
        ),
    )

    return FractalOrbitalCymaticOperator(
        matrix=matrix,
        orbital_component=orbital_component,
        phase_component=phase_component,
        scale_component=scale_component,
        coupling_component=coupling_component,
        alpha=alpha,
        beta=beta,
        gamma=gamma,
        eta=eta,
        coarse_modulus=coarse_modulus,
        fine_modulus=fine_modulus,
    )


@dataclass(frozen=True, slots=True)
class ParityCoupledFourierBlock:
    """Analytic 2x2 Fourier block for an even cyclic phase clock.

    The block applies when the state-sector contribution is scalar and the
    phase coupling is proportional to the odd-site projector.  In Fourier
    coordinates, that projector mixes only the pair k <-> k + L/2.
    """

    phase_index: int
    paired_phase_index: int
    refinement_origin: int
    scale_eigenvalue: int
    matrix: tuple[tuple[float, float], tuple[float, float]]
    eigenvalues: tuple[float, float]


def cyclic_laplacian_eigenvalue(modulus: int, phase_index: int) -> float:
    """Eigenvalue of (I-S)^T(I-S) on the cyclic Fourier character k."""

    if modulus <= 0:
        raise ValueError("modulus must be positive")
    k = int(phase_index) % modulus
    return 2.0 - 2.0 * cos(2.0 * pi * k / modulus)


def refinement_character_is_inherited(
    coarse_modulus: int,
    fine_modulus: int,
    phase_index: int,
) -> bool:
    """Whether a fine Fourier character is pulled back from the coarse clock."""

    branching = _check_refinement(coarse_modulus, fine_modulus)
    return int(phase_index) % fine_modulus % branching == 0


def refinement_character_origin(
    levels: Sequence[int],
    phase_index: int,
) -> int:
    """Earliest declared nested clock from which a final Fourier character lifts."""

    nested = tuple(int(level) for level in levels)
    if not nested:
        raise ValueError("at least one refinement level is required")
    if any(level <= 0 for level in nested):
        raise ValueError("refinement levels must be positive")
    if any(right % left != 0 for left, right in zip(nested, nested[1:])):
        raise ValueError("refinement levels must form a divisibility chain")

    fine = nested[-1]
    k = int(phase_index) % fine
    for level in nested:
        branching = fine // level
        if k % branching == 0:
            return level
    return fine


def parity_fourier_pair(
    modulus: int,
    phase_index: int,
) -> tuple[int, int]:
    """Fourier labels mixed by multiplication with the time-domain parity sign."""

    if modulus <= 0 or modulus % 2:
        raise ValueError("parity Fourier pairing requires a positive even modulus")
    half = modulus // 2
    k = int(phase_index) % half
    return k, k + half



def parity_refinement_is_compatible(
    coarse_modulus: int,
    fine_modulus: int,
) -> bool:
    """Whether odd-site parity coupling preserves the canonical refinement split.

    For an even fine clock and a divisor coarse_modulus, the odd-site
    multiplication projector commutes with the canonical refinement-detail
    projector exactly when the coarse clock is even.
    """

    _check_refinement(coarse_modulus, fine_modulus)
    if fine_modulus % 2:
        raise ValueError(
            "parity refinement compatibility requires an even fine modulus"
        )
    return coarse_modulus % 2 == 0


def parity_refinement_commutator_frobenius_squared(
    coarse_modulus: int,
    fine_modulus: int,
) -> Fraction:
    """Exact Frobenius energy of [D_refinement, Pi_odd].

    For even fine_modulus:
      - even coarse_modulus -> 0,
      - odd coarse_modulus -> coarse_modulus / 2.

    The odd case follows because every refinement fiber has even cardinality
    and alternating parity, contributing exactly 1/2 to the squared
    Frobenius norm of the commutator.
    """

    compatible = parity_refinement_is_compatible(
        coarse_modulus,
        fine_modulus,
    )
    if compatible:
        return Fraction(0, 1)
    return Fraction(coarse_modulus, 2)

def parity_projector_fourier_block() -> tuple[tuple[Fraction, Fraction], ...]:
    """Exact Fourier-pair matrix of the projector onto odd clock sites."""

    half = Fraction(1, 2)
    return (
        (half, -half),
        (-half, half),
    )


def three_state_permutation_irrep_projectors() -> tuple[Matrix, Matrix]:
    """Projectors for the natural three-state permutation representation of S3.

    Returns (P_trivial, P_standard).  The sign irrep is absent from the
    natural three-dimensional permutation representation.
    """

    third = Fraction(1, 3)
    trivial = tuple(
        tuple(third for _ in range(3))
        for _ in range(3)
    )
    standard = matrix_subtract(identity_matrix(3), trivial)
    return trivial, standard


def build_parity_coupled_fourier_block(
    *,
    modulus: int,
    phase_index: int,
    refinement_levels: Sequence[int],
    alpha: float,
    beta: float,
    gamma: float,
    eta: float,
    orbital_sector_eigenvalue: float,
    coupling_sector_eigenvalue: float,
) -> ParityCoupledFourierBlock:
    """Build the analytic 2x2 Fourier block for parity-selective coupling.

    This is representation-level mathematics.  It does not infer that an
    arbitrary PhaseNav coupling has parity form; callers must establish that
    structure independently.
    """

    coefficients = (
        float(alpha),
        float(beta),
        float(gamma),
        float(eta),
        float(orbital_sector_eigenvalue),
        float(coupling_sector_eigenvalue),
    )
    if any(not isfinite(value) for value in coefficients):
        raise ValueError("Fourier block coefficients must be finite")
    if any(value < 0.0 for value in coefficients[:4]):
        raise ValueError("cymatic operator coefficients must be non-negative")
    if orbital_sector_eigenvalue < 0.0 or coupling_sector_eigenvalue < 0.0:
        raise ValueError("sector eigenvalues must be non-negative")

    k, paired = parity_fourier_pair(modulus, phase_index)
    if not refinement_levels or int(refinement_levels[-1]) != int(modulus):
        raise ValueError("refinement_levels must terminate at modulus")

    origin = refinement_character_origin(refinement_levels, k)
    coarse = int(refinement_levels[-2]) if len(refinement_levels) > 1 else modulus
    scale = 0 if refinement_character_is_inherited(coarse, modulus, k) else 1

    left_phase = cyclic_laplacian_eigenvalue(modulus, k)
    right_phase = cyclic_laplacian_eigenvalue(modulus, paired)

    coupling_half = 0.5 * float(eta) * float(coupling_sector_eigenvalue)
    common = (
        float(alpha) * float(orbital_sector_eigenvalue)
        + float(gamma) * scale
        + coupling_half
    )
    left = common + float(beta) * left_phase
    right = common + float(beta) * right_phase
    off = -coupling_half

    center = 0.5 * (left + right)
    radius = sqrt((0.5 * (left - right)) ** 2 + off ** 2)

    return ParityCoupledFourierBlock(
        phase_index=k,
        paired_phase_index=paired,
        refinement_origin=origin,
        scale_eigenvalue=scale,
        matrix=((left, off), (off, right)),
        eigenvalues=(center - radius, center + radius),
    )


@dataclass(frozen=True, slots=True)
class CouplingEnergyPhaseProfile:
    """Exact phase-block profile of K^T K for a finite coupling report."""

    clock_modulus: int
    state_count: int
    phase_blocks: tuple[Matrix, ...]
    minimal_period: int
    fourier_cosets: tuple[tuple[int, ...], ...]

    @property
    def fourier_block_size_bound(self) -> int:
        return self.minimal_period

    @property
    def fourier_block_count(self) -> int:
        return len(self.fourier_cosets)


def periodic_fourier_cosets(
    modulus: int,
    period: int,
) -> tuple[tuple[int, ...], ...]:
    """Cosets of the Fourier-shift subgroup generated by a period-q coefficient.

    A coefficient sequence with period q on Z/LZ has Fourier support only at
    multiples of L/q.  Multiplication can therefore mix only characters inside
    these cosets.  Actual blocks may split further if some harmonics vanish.
    """

    modulus = int(modulus)
    period = int(period)
    if modulus <= 0 or period <= 0:
        raise ValueError("modulus and period must be positive")
    if modulus % period:
        raise ValueError("period must divide modulus")

    step = modulus // period
    return tuple(
        tuple(
            (base + harmonic * step) % modulus
            for harmonic in range(period)
        )
        for base in range(step)
    )


def combined_periodic_selector_period(
    modulus: int,
    periods: Sequence[int],
) -> int:
    """LCM period generated by several periodic coefficient fields."""

    modulus = int(modulus)
    resolved = tuple(int(period) for period in periods)
    if modulus <= 0:
        raise ValueError("modulus must be positive")
    if not resolved:
        raise ValueError("at least one period is required")
    if any(period <= 0 or modulus % period for period in resolved):
        raise ValueError("every period must be a positive divisor of modulus")

    combined = 1
    for period in resolved:
        combined = lcm(combined, period)
    return combined


def combined_periodic_fourier_cosets(
    modulus: int,
    periods: Sequence[int],
) -> tuple[tuple[int, ...], ...]:
    """Fourier cosets generated jointly by several periodic coefficient fields."""

    return periodic_fourier_cosets(
        modulus,
        combined_periodic_selector_period(modulus, periods),
    )



def periodic_mask_refinement_activation_level(
    selector_period: int,
    levels: Sequence[int],
) -> int:
    """Earliest refinement level compatible with a minimal-period mask."""

    nested = tuple(int(level) for level in levels)
    if not nested:
        raise ValueError("at least one refinement level is required")
    if any(level <= 0 for level in nested):
        raise ValueError("refinement levels must be positive")
    if any(right % left != 0 for left, right in zip(nested, nested[1:])):
        raise ValueError("refinement levels must form a divisibility chain")

    selector_period = int(selector_period)
    if selector_period <= 0 or nested[-1] % selector_period:
        raise ValueError(
            "selector_period must be a positive divisor of the final refinement level"
        )

    for level in nested:
        if level % selector_period == 0:
            return level

    raise RuntimeError("final refinement level must admit selector period")



def combined_periodic_selector_activation_level(
    periods: Sequence[int],
    levels: Sequence[int],
) -> int:
    """Activation level of the joint harmonic algebra generated by periods."""

    nested = tuple(int(level) for level in levels)
    if not nested:
        raise ValueError("at least one refinement level is required")
    joint_period = combined_periodic_selector_period(
        nested[-1],
        periods,
    )
    return periodic_mask_refinement_activation_level(
        joint_period,
        nested,
    )

def periodic_mask_preserves_refinement_origin_partition(
    selector_period: int,
    levels: Sequence[int],
) -> bool:
    """Whether a periodic mask preserves every nested refinement-origin class."""

    nested = tuple(int(level) for level in levels)
    activation = periodic_mask_refinement_activation_level(
        selector_period,
        nested,
    )
    return activation == nested[0]


def periodic_mask_refinement_is_compatible(
    selector_period: int,
    coarse_modulus: int,
    fine_modulus: int,
) -> bool:
    """Whether a minimal-period time mask preserves canonical coarse fibers.

    For a q-periodic mask on the fine clock, multiplication commutes with the
    canonical coarse projector iff q divides the coarse clock.
    """

    selector_period = int(selector_period)
    if selector_period <= 0 or fine_modulus % selector_period:
        raise ValueError("selector_period must be a positive divisor of fine_modulus")
    _check_refinement(coarse_modulus, fine_modulus)
    return coarse_modulus % selector_period == 0


def coupling_energy_phase_profile(
    report: PhaseOperatorCouplingReport,
) -> CouplingEnergyPhaseProfile:
    """Extract the exact time-periodic state blocks of K^T K.

    The PhaseNav joint/reference transitions advance the same phase tick.  Thus
    K^T K is block-diagonal in time before Fourier transformation.  The minimal
    period of those state blocks is P_coupling.
    """

    clock = int(report.clock_modulus)
    state_count = int(report.state_count)
    if clock <= 0 or state_count <= 0:
        raise ValueError("coupling report must have positive clock and state count")

    expected = clock * state_count
    residual = report.residual
    if len(residual) != expected or any(len(row) != expected for row in residual):
        raise ValueError("coupling residual shape does not match report dimensions")

    energy = matrix_multiply(
        transpose(residual),
        residual,
    )

    for row_index, row in enumerate(energy):
        row_phase = row_index % clock
        for column_index, value in enumerate(row):
            if value != 0 and column_index % clock != row_phase:
                raise ValueError(
                    "coupling energy is not phase-block diagonal "
                    "under the declared joint-clock indexing"
                )

    phase_blocks = tuple(
        tuple(
            tuple(
                energy[
                    left_state * clock + phase
                ][
                    right_state * clock + phase
                ]
                for right_state in range(state_count)
            )
            for left_state in range(state_count)
        )
        for phase in range(clock)
    )

    minimal_period = clock
    for candidate in range(1, clock + 1):
        if clock % candidate:
            continue
        if all(
            phase_blocks[index] == phase_blocks[index % candidate]
            for index in range(clock)
        ):
            minimal_period = candidate
            break

    return CouplingEnergyPhaseProfile(
        clock_modulus=clock,
        state_count=state_count,
        phase_blocks=phase_blocks,
        minimal_period=minimal_period,
        fourier_cosets=periodic_fourier_cosets(
            clock,
            minimal_period,
        ),
    )


@dataclass(frozen=True, slots=True)
class PhaseOperatorPeriodHierarchy:
    """Finite period hierarchy from phase syntax down to coupling energy."""

    phase_period: int
    word_period: int
    behavior_period: int
    coupling_period: int

    def __post_init__(self) -> None:
        periods = (
            self.phase_period,
            self.word_period,
            self.behavior_period,
            self.coupling_period,
        )
        if any(period <= 0 for period in periods):
            raise ValueError("all hierarchy periods must be positive")
        if self.phase_period % self.word_period:
            raise ValueError("word period must divide phase period")
        if self.word_period % self.behavior_period:
            raise ValueError("behavior period must divide word period")
        if self.behavior_period % self.coupling_period:
            raise ValueError("coupling period must divide behavior period")

    @property
    def directed_residual_period(self) -> int:
        return self.behavior_period

    @property
    def coupling_energy_period(self) -> int:
        return self.coupling_period

    @property
    def spectral_phase_block_size_bound(self) -> int:
        return self.coupling_period


def build_phase_operator_period_hierarchy(
    controller: MatchedPhaseWordController,
    validation_states: Sequence[RelationalState],
    *,
    reference_word: Sequence[Operator] | None = None,
) -> PhaseOperatorPeriodHierarchy:
    """Build P_coupling | P_behavior | P_word | P_phase on one finite domain."""

    from .word_graph import (
        build_phase_word_graph,
        quotient_phase_word_graph_by_behavior,
    )

    frozen = tuple(validation_states)
    if not frozen:
        raise ValueError("at least one validation state is required")

    word_graph = build_phase_word_graph(controller)
    behavior_graph = quotient_phase_word_graph_by_behavior(
        controller,
        frozen,
    )
    report = phase_operator_coupling_report(
        controller,
        frozen,
        reference_word=reference_word,
    )
    residual_profile = coupling_residual_phase_profile(report)
    coupling = coupling_energy_phase_profile(report)

    if residual_profile.minimal_period != behavior_graph.behavioral_period:
        raise RuntimeError(
            "directed coupling residual period must equal behavioral period "
            "on the declared closed validation domain"
        )

    return PhaseOperatorPeriodHierarchy(
        phase_period=controller.law.common_modulus,
        word_period=word_graph.minimal_period,
        behavior_period=behavior_graph.behavioral_period,
        coupling_period=coupling.minimal_period,
    )


@dataclass(frozen=True, slots=True)
class CouplingResidualPhaseProfile:
    """Phase-aligned directed residual blocks before Gram compression."""

    clock_modulus: int
    state_count: int
    phase_blocks: tuple[Matrix, ...]
    minimal_period: int


def coupling_residual_phase_profile(
    report: PhaseOperatorCouplingReport,
) -> CouplingResidualPhaseProfile:
    """Extract R_t from K before K^T K discards orientation information."""

    clock = int(report.clock_modulus)
    state_count = int(report.state_count)
    if clock <= 0 or state_count <= 0:
        raise ValueError("coupling report must have positive clock and state count")

    expected = clock * state_count
    residual = report.residual
    if len(residual) != expected or any(len(row) != expected for row in residual):
        raise ValueError("coupling residual shape does not match report dimensions")

    blocks: list[Matrix] = []
    for phase in range(clock):
        target_phase = (phase + 1) % clock

        for left_state in range(state_count):
            row_index = left_state * clock + phase
            for column_index, value in enumerate(residual[row_index]):
                if value != 0 and column_index % clock != target_phase:
                    raise ValueError(
                        "coupling residual leaves the declared one-tick phase advance"
                    )

        block = tuple(
            tuple(
                residual[
                    left_state * clock + phase
                ][
                    right_state * clock + target_phase
                ]
                for right_state in range(state_count)
            )
            for left_state in range(state_count)
        )
        blocks.append(block)

    frozen_blocks = tuple(blocks)
    minimal_period = clock
    for candidate in range(1, clock + 1):
        if clock % candidate:
            continue
        if all(
            frozen_blocks[index] == frozen_blocks[index % candidate]
            for index in range(clock)
        ):
            minimal_period = candidate
            break

    return CouplingResidualPhaseProfile(
        clock_modulus=clock,
        state_count=state_count,
        phase_blocks=frozen_blocks,
        minimal_period=minimal_period,
    )


def _exact_fraction(value: Scalar) -> Fraction:
    if isinstance(value, bool):
        return Fraction(int(value), 1)
    if isinstance(value, int):
        return Fraction(value, 1)
    if isinstance(value, Fraction):
        return value
    raise ValueError(
        "exact harmonic support requires integer or Fraction matrix entries"
    )


def _trim_polynomial(
    coefficients: Sequence[Fraction | int],
) -> tuple[Fraction, ...]:
    values = [Fraction(value) for value in coefficients]
    if not values:
        return (Fraction(0),)
    while len(values) > 1 and values[-1] == 0:
        values.pop()
    return tuple(values)


def _polynomial_remainder(
    dividend: Sequence[Fraction | int],
    divisor: Sequence[Fraction | int],
) -> tuple[Fraction, ...]:
    remainder = list(_trim_polynomial(dividend))
    divisor_values = list(_trim_polynomial(divisor))
    if len(divisor_values) == 1 and divisor_values[0] == 0:
        raise ZeroDivisionError("zero polynomial divisor")

    while (
        len(remainder) >= len(divisor_values)
        and any(remainder)
    ):
        coefficient = (
            remainder[-1]
            / divisor_values[-1]
        )
        shift = len(remainder) - len(divisor_values)
        for index, value in enumerate(divisor_values):
            remainder[shift + index] -= coefficient * value
        remainder = list(_trim_polynomial(remainder))

    return tuple(remainder)


def _polynomial_exact_divide(
    dividend: Sequence[Fraction | int],
    divisor: Sequence[Fraction | int],
) -> tuple[Fraction, ...]:
    dividend_values = list(_trim_polynomial(dividend))
    divisor_values = list(_trim_polynomial(divisor))
    if len(divisor_values) == 1 and divisor_values[0] == 0:
        raise ZeroDivisionError("zero polynomial divisor")

    degree_difference = len(dividend_values) - len(divisor_values)
    if degree_difference < 0:
        raise ValueError("polynomial division is not exact")

    quotient = [Fraction(0)] * (degree_difference + 1)
    remainder = dividend_values

    while (
        len(remainder) >= len(divisor_values)
        and any(remainder)
    ):
        coefficient = (
            remainder[-1]
            / divisor_values[-1]
        )
        shift = len(remainder) - len(divisor_values)
        quotient[shift] = coefficient
        for index, value in enumerate(divisor_values):
            remainder[shift + index] -= coefficient * value
        remainder = list(_trim_polynomial(remainder))

    if any(remainder):
        raise ValueError("polynomial division is not exact")

    return _trim_polynomial(quotient)


def _positive_divisors(value: int) -> tuple[int, ...]:
    if value <= 0:
        raise ValueError("value must be positive")
    return tuple(
        divisor
        for divisor in range(1, value + 1)
        if value % divisor == 0
    )


@lru_cache(maxsize=None)
def _cyclotomic_polynomial(
    order: int,
) -> tuple[Fraction, ...]:
    if order <= 0:
        raise ValueError("cyclotomic order must be positive")

    polynomial: tuple[Fraction, ...] = tuple(
        [Fraction(-1)]
        + [Fraction(0)] * (order - 1)
        + [Fraction(1)]
    )

    for divisor in _positive_divisors(order):
        if divisor == order:
            continue
        polynomial = _polynomial_exact_divide(
            polynomial,
            _cyclotomic_polynomial(divisor),
        )

    return polynomial


def _matrix_field_minimal_period(
    phase_blocks: Sequence[Sequence[Sequence[Scalar]]],
) -> int:
    frozen = tuple(
        tuple(tuple(row) for row in matrix)
        for matrix in phase_blocks
    )
    if not frozen:
        raise ValueError("matrix field must contain at least one phase block")

    for candidate in range(1, len(frozen) + 1):
        if len(frozen) % candidate:
            continue
        if all(
            frozen[index] == frozen[index % candidate]
            for index in range(len(frozen))
        ):
            return candidate

    return len(frozen)


def _validate_exact_square_matrix_field(
    phase_blocks: Sequence[Sequence[Sequence[Scalar]]],
) -> tuple[tuple[tuple[Fraction, ...], ...], ...]:
    if not phase_blocks:
        raise ValueError("matrix field must contain at least one phase block")

    dimension = _require_square(
        phase_blocks[0],
        name="phase block",
    )
    if dimension <= 0:
        raise ValueError("matrix field dimension must be positive")
    frozen: list[tuple[tuple[Fraction, ...], ...]] = []

    for matrix in phase_blocks:
        if _require_square(matrix, name="phase block") != dimension:
            raise ValueError("all phase blocks must have one common dimension")
        frozen.append(
            tuple(
                tuple(_exact_fraction(value) for value in row)
                for row in matrix
            )
        )

    return tuple(frozen)


def _harmonic_order(
    period: int,
    harmonic_index: int,
) -> int:
    index = int(harmonic_index) % period
    if index == 0:
        return 1
    return period // gcd(period, index)


@dataclass(frozen=True, slots=True)
class ExactHarmonicSupport:
    """Exact rational Fourier-support metadata for a matrix-valued phase field."""

    clock_modulus: int
    minimal_period: int
    active_period_indices: tuple[int, ...]
    active_orders: tuple[int, ...]
    lifted_clock_indices: tuple[int, ...]
    mixing_component_size: int
    mixing_components: tuple[tuple[int, ...], ...]
    zero_field: bool

    @property
    def support_generates_minimal_period(self) -> bool:
        return self.mixing_component_size == self.minimal_period


def exact_matrix_harmonic_support(
    phase_blocks: Sequence[Sequence[Sequence[Scalar]]],
) -> ExactHarmonicSupport:
    """Compute exact dual support using cyclotomic divisibility over Q.

    The input is a matrix-valued field sampled on one full finite phase clock.
    Entries must be integers or Fractions.  No floating tolerance is used.

    For a minimal period q, the harmonic m has root order
    q/gcd(q,m).  A rational entry polynomial vanishes on that Galois orbit iff
    it is divisible by the corresponding cyclotomic polynomial.
    """

    frozen = _validate_exact_square_matrix_field(phase_blocks)
    clock = len(frozen)
    period = _matrix_field_minimal_period(frozen)
    base = frozen[:period]
    dimension = len(base[0])

    active_by_order: dict[int, bool] = {}
    active_indices: list[int] = []

    for harmonic in range(period):
        order = _harmonic_order(period, harmonic)
        active = active_by_order.get(order)

        if active is None:
            cyclotomic = _cyclotomic_polynomial(order)
            active = False

            for row in range(dimension):
                for column in range(dimension):
                    polynomial = tuple(
                        base[phase][row][column]
                        for phase in range(period)
                    )
                    if any(
                        _polynomial_remainder(
                            polynomial,
                            cyclotomic,
                        )
                    ):
                        active = True
                        break
                if active:
                    break

            active_by_order[order] = active

        if active:
            active_indices.append(harmonic)

    active_period_indices = tuple(active_indices)
    active_orders = tuple(
        sorted(
            {
                _harmonic_order(period, harmonic)
                for harmonic in active_period_indices
            }
        )
    )

    lift = clock // period
    lifted = tuple(
        sorted(
            {
                (harmonic * lift) % clock
                for harmonic in active_period_indices
            }
        )
    )

    nonzero_shifts = tuple(
        shift
        for shift in lifted
        if shift % clock
    )
    subgroup_step = clock
    for shift in nonzero_shifts:
        subgroup_step = gcd(subgroup_step, shift)

    mixing_component_size = clock // subgroup_step
    mixing_components = tuple(
        tuple(
            (base_index + multiple * subgroup_step) % clock
            for multiple in range(mixing_component_size)
        )
        for base_index in range(subgroup_step)
    )

    zero_field = not active_period_indices

    return ExactHarmonicSupport(
        clock_modulus=clock,
        minimal_period=period,
        active_period_indices=active_period_indices,
        active_orders=active_orders,
        lifted_clock_indices=lifted,
        mixing_component_size=mixing_component_size,
        mixing_components=mixing_components,
        zero_field=zero_field,
    )


def exact_invariant_sector_harmonic_support(
    phase_blocks: Sequence[Sequence[Sequence[Scalar]]],
    projector: Sequence[Sequence[Scalar]],
) -> ExactHarmonicSupport:
    """Exact harmonic support after projection to a declared invariant sector.

    The projector must be exact, symmetric and idempotent, and it must commute
    with every phase block.  This prevents silently projecting a non-invariant
    state subspace.
    """

    frozen = _validate_exact_square_matrix_field(phase_blocks)
    dimension = len(frozen[0])

    if _require_square(projector, name="sector projector") != dimension:
        raise ValueError("sector projector dimension must match phase blocks")

    exact_projector: Matrix = tuple(
        tuple(_exact_fraction(value) for value in row)
        for row in projector
    )

    if not any(
        value != 0
        for row in exact_projector
        for value in row
    ):
        raise ValueError("sector projector must be non-zero")

    if transpose(exact_projector) != exact_projector:
        raise ValueError("sector projector must be symmetric")

    if matrix_multiply(
        exact_projector,
        exact_projector,
    ) != exact_projector:
        raise ValueError("sector projector must be idempotent")

    projected: list[Matrix] = []

    for matrix in frozen:
        left = matrix_multiply(exact_projector, matrix)
        right = matrix_multiply(matrix, exact_projector)
        if left != right:
            raise ValueError(
                "sector projector must commute with every phase block"
            )
        projected.append(
            matrix_multiply(
                left,
                exact_projector,
            )
        )

    return exact_matrix_harmonic_support(projected)


def cyclic_support_sumset(
    indices: Sequence[int],
    modulus: int,
) -> tuple[int, ...]:
    """Exact additive closure S+S for Fourier indices on Z/modulus Z."""

    modulus = int(modulus)
    if modulus <= 0:
        raise ValueError("modulus must be positive")
    resolved = tuple(
        sorted(
            {
                int(index) % modulus
                for index in indices
            }
        )
    )
    return tuple(
        sorted(
            {
                (left + right) % modulus
                for left in resolved
                for right in resolved
            }
        )
    )


@dataclass(frozen=True, slots=True)
class GramHarmonicTransferReport:
    """Exact support transfer from directed residual R_t to Gram energy R_t^T R_t."""

    clock_modulus: int
    residual_support: ExactHarmonicSupport
    energy_support: ExactHarmonicSupport
    quadratic_closure: tuple[int, ...]
    retained_indices: tuple[int, ...]
    residual_only_indices: tuple[int, ...]
    energy_only_indices: tuple[int, ...]

    @property
    def quadratic_support_gate_passes(self) -> bool:
        return set(
            self.energy_support.lifted_clock_indices
        ).issubset(
            set(self.quadratic_closure)
        )


def gram_harmonic_transfer_report(
    residual_profile: CouplingResidualPhaseProfile,
    energy_profile: CouplingEnergyPhaseProfile,
) -> GramHarmonicTransferReport:
    """Compare exact directed and Gram-energy Fourier supports.

    Time-domain multiplication becomes convolution in the cyclic dual group.
    Therefore the Gram-energy support must lie inside S_R + S_R.  For real
    rational fields S_R is inversion-symmetric, so this also equals S_R-S_R.
    """

    if residual_profile.clock_modulus != energy_profile.clock_modulus:
        raise ValueError("residual and energy profiles must use one clock")
    if residual_profile.state_count != energy_profile.state_count:
        raise ValueError("residual and energy profiles must use one state dimension")

    residual_support = exact_matrix_harmonic_support(
        residual_profile.phase_blocks,
    )
    energy_support = exact_matrix_harmonic_support(
        energy_profile.phase_blocks,
    )

    clock = residual_profile.clock_modulus
    quadratic_closure = cyclic_support_sumset(
        residual_support.lifted_clock_indices,
        clock,
    )

    residual_indices = set(
        residual_support.lifted_clock_indices
    )
    energy_indices = set(
        energy_support.lifted_clock_indices
    )

    report = GramHarmonicTransferReport(
        clock_modulus=clock,
        residual_support=residual_support,
        energy_support=energy_support,
        quadratic_closure=quadratic_closure,
        retained_indices=tuple(
            sorted(residual_indices & energy_indices)
        ),
        residual_only_indices=tuple(
            sorted(residual_indices - energy_indices)
        ),
        energy_only_indices=tuple(
            sorted(energy_indices - residual_indices)
        ),
    )

    if not report.quadratic_support_gate_passes:
        raise RuntimeError(
            "Gram-energy harmonic support escaped the exact residual quadratic closure"
        )

    return report


@dataclass(frozen=True, slots=True)
class InvariantSectorHarmonicDecomposition:
    """Exact direct-sum harmonic decomposition over invariant state sectors."""

    clock_modulus: int
    global_support: ExactHarmonicSupport
    sector_supports: tuple[ExactHarmonicSupport, ...]
    sector_period_lcm: int
    support_union_indices: tuple[int, ...]


def exact_invariant_sector_harmonic_decomposition(
    phase_blocks: Sequence[Sequence[Sequence[Scalar]]],
    projectors: Sequence[Sequence[Sequence[Scalar]]],
) -> InvariantSectorHarmonicDecomposition:
    """Decompose an exact matrix field across a complete orthogonal projector family.

    The projectors must be non-zero, symmetric, idempotent, pairwise orthogonal,
    sum exactly to identity, and commute with every phase block.
    """

    frozen = _validate_exact_square_matrix_field(phase_blocks)
    dimension = len(frozen[0])
    if not projectors:
        raise ValueError("at least one invariant sector projector is required")

    exact_projectors: list[Matrix] = []
    sector_supports: list[ExactHarmonicSupport] = []

    for projector in projectors:
        if _require_square(projector, name="sector projector") != dimension:
            raise ValueError("sector projector dimension must match phase blocks")

        exact_projector: Matrix = tuple(
            tuple(_exact_fraction(value) for value in row)
            for row in projector
        )

        if not any(
            value != 0
            for row in exact_projector
            for value in row
        ):
            raise ValueError("sector projector must be non-zero")
        if transpose(exact_projector) != exact_projector:
            raise ValueError("sector projector must be symmetric")
        if matrix_multiply(
            exact_projector,
            exact_projector,
        ) != exact_projector:
            raise ValueError("sector projector must be idempotent")

        for matrix in frozen:
            if matrix_multiply(
                exact_projector,
                matrix,
            ) != matrix_multiply(
                matrix,
                exact_projector,
            ):
                raise ValueError(
                    "sector projector must commute with every phase block"
                )

        exact_projectors.append(exact_projector)
        sector_supports.append(
            exact_invariant_sector_harmonic_support(
                frozen,
                exact_projector,
            )
        )

    zero: Matrix = tuple(
        tuple(Fraction(0) for _ in range(dimension))
        for _ in range(dimension)
    )

    for left_index, left in enumerate(exact_projectors):
        for right_index in range(left_index + 1, len(exact_projectors)):
            right = exact_projectors[right_index]
            if matrix_multiply(left, right) != zero:
                raise ValueError(
                    "sector projectors must be pairwise orthogonal"
                )

    total = zero
    for projector in exact_projectors:
        total = matrix_add(total, projector)

    if total != identity_matrix(dimension):
        raise ValueError(
            "sector projectors must form a complete resolution of identity"
        )

    global_support = exact_matrix_harmonic_support(frozen)

    sector_period_lcm = 1
    for support in sector_supports:
        sector_period_lcm = lcm(
            sector_period_lcm,
            support.minimal_period,
        )

    support_union_indices = tuple(
        sorted(
            {
                harmonic
                for support in sector_supports
                for harmonic in support.lifted_clock_indices
            }
        )
    )

    if sector_period_lcm != global_support.minimal_period:
        raise RuntimeError(
            "sector-period LCM does not reconstruct global minimal period"
        )

    if support_union_indices != global_support.lifted_clock_indices:
        raise RuntimeError(
            "sector harmonic-support union does not reconstruct global support"
        )

    return InvariantSectorHarmonicDecomposition(
        clock_modulus=len(frozen),
        global_support=global_support,
        sector_supports=tuple(sector_supports),
        sector_period_lcm=sector_period_lcm,
        support_union_indices=support_union_indices,
    )


@dataclass(frozen=True, slots=True)
class LaggedCrossResponseProfile:
    """Exact lagged cross-response of directed residual blocks.

    For residual blocks R_t and non-zero cyclic lag ell:
      X_t = R_t^T R_{t+ell}
      S_t = (X_t + X_t^T)/2
      Omega_t = (X_t - X_t^T)/2

    Omega_t is an antisymmetric orientation tensor.  No Berry-curvature or
    physical-transport interpretation is implied.
    """

    clock_modulus: int
    state_count: int
    lag: int
    cross_tensors: tuple[Matrix, ...]
    symmetric_tensors: tuple[Matrix, ...]
    orientation_tensors: tuple[Matrix, ...]
    cross_period: int
    symmetric_period: int
    orientation_period: int
    orientation_frobenius_squared: tuple[Fraction, ...]
    mean_orientation_frobenius_squared: Fraction

    @property
    def has_directed_orientation(self) -> bool:
        return any(
            value != 0
            for value in self.orientation_frobenius_squared
        )


def lagged_cross_response_profile(
    residual_profile: CouplingResidualPhaseProfile,
    *,
    lag: int = 1,
) -> LaggedCrossResponseProfile:
    """Build exact phase-resolved lagged symmetric/orientation tensors."""

    clock = int(residual_profile.clock_modulus)
    state_count = int(residual_profile.state_count)
    if clock <= 1:
        raise ValueError(
            "lagged cross-response requires a phase clock larger than one"
        )

    resolved_lag = int(lag) % clock
    if resolved_lag == 0:
        raise ValueError(
            "lagged cross-response requires a non-zero cyclic lag"
        )

    blocks = _validate_exact_square_matrix_field(
        residual_profile.phase_blocks,
    )
    if len(blocks) != clock:
        raise ValueError(
            "residual profile block count must match clock modulus"
        )
    if len(blocks[0]) != state_count:
        raise ValueError(
            "residual profile state count must match block dimension"
        )

    cross: list[Matrix] = []
    symmetric: list[Matrix] = []
    orientation: list[Matrix] = []
    orientation_norms: list[Fraction] = []

    half = Fraction(1, 2)

    for phase in range(clock):
        current = blocks[phase]
        shifted = blocks[(phase + resolved_lag) % clock]

        cross_tensor = matrix_multiply(
            transpose(current),
            shifted,
        )
        cross_transpose = transpose(cross_tensor)

        symmetric_tensor = matrix_scale(
            half,
            matrix_add(
                cross_tensor,
                cross_transpose,
            ),
        )
        orientation_tensor = matrix_scale(
            half,
            matrix_subtract(
                cross_tensor,
                cross_transpose,
            ),
        )

        if transpose(symmetric_tensor) != symmetric_tensor:
            raise RuntimeError(
                "lagged symmetric tensor lost exact symmetry"
            )
        if transpose(orientation_tensor) != matrix_scale(
            -1,
            orientation_tensor,
        ):
            raise RuntimeError(
                "lagged orientation tensor lost exact antisymmetry"
            )

        orientation_norm = sum(
            _exact_fraction(value) * _exact_fraction(value)
            for row in orientation_tensor
            for value in row
        )

        cross.append(cross_tensor)
        symmetric.append(symmetric_tensor)
        orientation.append(orientation_tensor)
        orientation_norms.append(orientation_norm)

    frozen_cross = tuple(cross)
    frozen_symmetric = tuple(symmetric)
    frozen_orientation = tuple(orientation)
    frozen_norms = tuple(orientation_norms)

    return LaggedCrossResponseProfile(
        clock_modulus=clock,
        state_count=state_count,
        lag=resolved_lag,
        cross_tensors=frozen_cross,
        symmetric_tensors=frozen_symmetric,
        orientation_tensors=frozen_orientation,
        cross_period=_matrix_field_minimal_period(frozen_cross),
        symmetric_period=_matrix_field_minimal_period(frozen_symmetric),
        orientation_period=_matrix_field_minimal_period(frozen_orientation),
        orientation_frobenius_squared=frozen_norms,
        mean_orientation_frobenius_squared=(
            sum(frozen_norms, Fraction(0, 1))
            / clock
        ),
    )


@dataclass(frozen=True, slots=True)
class MultiLagOrientationSpectrum:
    """Exact family of lagged orientation responses over all non-zero cyclic lags."""

    clock_modulus: int
    state_count: int
    profiles: tuple[LaggedCrossResponseProfile, ...]
    active_lags: tuple[int, ...]
    inactive_lags: tuple[int, ...]
    mean_orientation_by_lag: tuple[Fraction, ...]
    activity_by_lag: tuple[bool, ...]
    activity_period: int
    mean_orientation_period: int
    orientation_family_period: int
    mean_lag_harmonic_support: ExactHarmonicSupport

    def profile_for_lag(self, lag: int) -> LaggedCrossResponseProfile:
        resolved = int(lag) % self.clock_modulus
        if resolved == 0:
            raise ValueError("zero cyclic lag has no orientation profile")
        return self.profiles[resolved - 1]


def _minimal_period_sequence(
    sequence: Sequence[object],
) -> int:
    frozen = tuple(sequence)
    if not frozen:
        raise ValueError("period sequence must be non-empty")
    for candidate in range(1, len(frozen) + 1):
        if len(frozen) % candidate:
            continue
        if all(
            frozen[index] == frozen[index % candidate]
            for index in range(len(frozen))
        ):
            return candidate
    return len(frozen)


def multi_lag_orientation_spectrum(
    residual_profile: CouplingResidualPhaseProfile,
) -> MultiLagOrientationSpectrum:
    """Evaluate exact orientation response for every non-zero cyclic lag.

    The lag-zero slot is retained as an explicit zero in the scalar activity
    sequences so their cyclic period is defined on the full lag group Z/LZ.
    """

    clock = int(residual_profile.clock_modulus)
    state_count = int(residual_profile.state_count)
    if clock <= 1:
        raise ValueError(
            "multi-lag orientation requires a phase clock larger than one"
        )

    profiles = tuple(
        lagged_cross_response_profile(
            residual_profile,
            lag=lag,
        )
        for lag in range(1, clock)
    )

    active_lags = tuple(
        profile.lag
        for profile in profiles
        if profile.has_directed_orientation
    )
    inactive_lags = tuple(
        profile.lag
        for profile in profiles
        if not profile.has_directed_orientation
    )

    mean_orientation_by_lag = (
        Fraction(0, 1),
        *tuple(
            profile.mean_orientation_frobenius_squared
            for profile in profiles
        ),
    )
    activity_by_lag = (
        False,
        *tuple(
            profile.has_directed_orientation
            for profile in profiles
        ),
    )

    for profile in profiles:
        reverse_lag = (-profile.lag) % clock
        reverse_profile = profiles[reverse_lag - 1]
        for phase in range(clock):
            expected = matrix_scale(
                -1,
                profile.orientation_tensors[
                    (phase - profile.lag) % clock
                ],
            )
            if reverse_profile.orientation_tensors[phase] != expected:
                raise RuntimeError(
                    "reverse-lag orientation identity failed"
                )

        if (
            reverse_profile.mean_orientation_frobenius_squared
            != profile.mean_orientation_frobenius_squared
        ):
            raise RuntimeError(
                "reverse-lag orientation magnitude invariance failed"
            )

    zero_matrix: Matrix = tuple(
        tuple(Fraction(0, 1) for _ in range(state_count))
        for _ in range(state_count)
    )
    orientation_family = (
        tuple(zero_matrix for _ in range(clock)),
        *tuple(
            profile.orientation_tensors
            for profile in profiles
        ),
    )

    activity_period = _minimal_period_sequence(
        activity_by_lag,
    )
    mean_orientation_period = _minimal_period_sequence(
        mean_orientation_by_lag,
    )
    orientation_family_period = _minimal_period_sequence(
        orientation_family,
    )

    residual_period = int(residual_profile.minimal_period)
    for label, period in (
        ("activity", activity_period),
        ("mean orientation", mean_orientation_period),
        ("orientation family", orientation_family_period),
    ):
        if residual_period % period:
            raise RuntimeError(
                f"{label} lag period must divide directed residual period"
            )

    mean_lag_field = tuple(
        ((value,),)
        for value in mean_orientation_by_lag
    )

    return MultiLagOrientationSpectrum(
        clock_modulus=clock,
        state_count=state_count,
        profiles=profiles,
        active_lags=active_lags,
        inactive_lags=inactive_lags,
        mean_orientation_by_lag=mean_orientation_by_lag,
        activity_by_lag=activity_by_lag,
        activity_period=activity_period,
        mean_orientation_period=mean_orientation_period,
        orientation_family_period=orientation_family_period,
        mean_lag_harmonic_support=exact_matrix_harmonic_support(
            mean_lag_field,
        ),
    )


def _exact_matrix_rank(
    matrix: Sequence[Sequence[Scalar]],
) -> int:
    """Exact row rank over Q for integer/Fraction matrices."""

    if not matrix:
        return 0
    width = len(matrix[0])
    if any(len(row) != width for row in matrix):
        raise ValueError("matrix rows must have equal length")

    rows = [
        [_exact_fraction(value) for value in row]
        for row in matrix
    ]
    row_count = len(rows)
    rank = 0
    column = 0

    while rank < row_count and column < width:
        pivot = next(
            (
                row
                for row in range(rank, row_count)
                if rows[row][column] != 0
            ),
            None,
        )
        if pivot is None:
            column += 1
            continue

        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        pivot_value = rows[rank][column]
        rows[rank] = [
            value / pivot_value
            for value in rows[rank]
        ]

        for row in range(row_count):
            if row == rank:
                continue
            factor = rows[row][column]
            if factor == 0:
                continue
            rows[row] = [
                current - factor * pivot_entry
                for current, pivot_entry in zip(
                    rows[row],
                    rows[rank],
                )
            ]

        rank += 1
        column += 1

    return rank


@dataclass(frozen=True, slots=True)
class ResidualRelationalGramProfile:
    """Complete cross-time Gram representation of a directed residual sequence."""

    clock_modulus: int
    state_count: int
    cross_blocks: tuple[tuple[Matrix, ...], ...]
    block_gram: Matrix
    exact_rank: int
    instantaneous_grams: tuple[Matrix, ...]

    @property
    def block_dimension(self) -> int:
        return self.clock_modulus * self.state_count


def residual_relational_gram_profile(
    residual_profile: CouplingResidualPhaseProfile,
) -> ResidualRelationalGramProfile:
    """Build all R_t^T R_s and the complete block Gram matrix.

    If W = [R_0 R_1 ... R_{L-1}] is the horizontal concatenation, the returned
    block matrix is exactly W^T W.  It is therefore invariant under one common
    left orthogonal transformation R_t -> Q R_t.
    """

    clock = int(residual_profile.clock_modulus)
    state_count = int(residual_profile.state_count)
    blocks = _validate_exact_square_matrix_field(
        residual_profile.phase_blocks,
    )

    if len(blocks) != clock:
        raise ValueError(
            "residual profile block count must match clock modulus"
        )
    if len(blocks[0]) != state_count:
        raise ValueError(
            "residual profile state count must match block dimension"
        )

    cross_blocks = tuple(
        tuple(
            matrix_multiply(
                transpose(blocks[left_phase]),
                blocks[right_phase],
            )
            for right_phase in range(clock)
        )
        for left_phase in range(clock)
    )

    block_dimension = clock * state_count
    block_gram: Matrix = tuple(
        tuple(
            cross_blocks[
                row // state_count
            ][
                column // state_count
            ][
                row % state_count
            ][
                column % state_count
            ]
            for column in range(block_dimension)
        )
        for row in range(block_dimension)
    )

    if transpose(block_gram) != block_gram:
        raise RuntimeError(
            "residual relational Gram matrix lost exact symmetry"
        )

    instantaneous_grams = tuple(
        cross_blocks[phase][phase]
        for phase in range(clock)
    )

    return ResidualRelationalGramProfile(
        clock_modulus=clock,
        state_count=state_count,
        cross_blocks=cross_blocks,
        block_gram=block_gram,
        exact_rank=_exact_matrix_rank(block_gram),
        instantaneous_grams=instantaneous_grams,
    )


def left_transform_residual_profile(
    residual_profile: CouplingResidualPhaseProfile,
    transform: Sequence[Sequence[Scalar]],
) -> CouplingResidualPhaseProfile:
    """Apply one common exact left transform to every residual block."""

    blocks = _validate_exact_square_matrix_field(
        residual_profile.phase_blocks,
    )
    state_count = int(residual_profile.state_count)
    if _require_square(transform, name="left transform") != state_count:
        raise ValueError(
            "left transform dimension must match residual state dimension"
        )

    exact_transform: Matrix = tuple(
        tuple(_exact_fraction(value) for value in row)
        for row in transform
    )

    transformed = tuple(
        matrix_multiply(
            exact_transform,
            block,
        )
        for block in blocks
    )

    return CouplingResidualPhaseProfile(
        clock_modulus=residual_profile.clock_modulus,
        state_count=state_count,
        phase_blocks=transformed,
        minimal_period=_matrix_field_minimal_period(
            transformed,
        ),
    )


@dataclass(frozen=True, slots=True)
class ResidualPhaseKernelProfile:
    clock_modulus: int
    state_count: int
    kernel: Matrix
    exact_rank: int
    lag_autocorrelation: tuple[Fraction, ...]
    lag_autocorrelation_period: int
    residual_harmonic_support: ExactHarmonicSupport
    lag_harmonic_support: ExactHarmonicSupport


def residual_phase_kernel_profile(
    residual_profile: CouplingResidualPhaseProfile,
) -> ResidualPhaseKernelProfile:
    """Build the exact scalar Frobenius Gram kernel across phase ticks."""

    clock = int(residual_profile.clock_modulus)
    state_count = int(residual_profile.state_count)
    blocks = _validate_exact_square_matrix_field(
        residual_profile.phase_blocks,
    )
    if len(blocks) != clock:
        raise ValueError("residual block count must match clock modulus")
    if len(blocks[0]) != state_count:
        raise ValueError("residual state count must match block dimension")

    kernel: Matrix = tuple(
        tuple(
            sum(
                blocks[left_phase][row][column]
                * blocks[right_phase][row][column]
                for row in range(state_count)
                for column in range(state_count)
            )
            for right_phase in range(clock)
        )
        for left_phase in range(clock)
    )

    if transpose(kernel) != kernel:
        raise RuntimeError("phase kernel lost exact symmetry")

    lag_autocorrelation = tuple(
        sum(
            kernel[phase][(phase + lag) % clock]
            for phase in range(clock)
        )
        / clock
        for lag in range(clock)
    )

    residual_harmonic_support = exact_matrix_harmonic_support(
        blocks,
    )
    lag_harmonic_support = exact_matrix_harmonic_support(
        tuple(((value,),) for value in lag_autocorrelation)
    )
    lag_autocorrelation_period = _minimal_period_sequence(
        lag_autocorrelation,
    )

    if (
        lag_harmonic_support.lifted_clock_indices
        != residual_harmonic_support.lifted_clock_indices
    ):
        raise RuntimeError(
            "lag autocorrelation support must equal directed residual support"
        )
    if lag_autocorrelation_period != residual_profile.minimal_period:
        raise RuntimeError(
            "lag autocorrelation period must equal directed residual period"
        )

    return ResidualPhaseKernelProfile(
        clock_modulus=clock,
        state_count=state_count,
        kernel=kernel,
        exact_rank=_exact_matrix_rank(kernel),
        lag_autocorrelation=lag_autocorrelation,
        lag_autocorrelation_period=lag_autocorrelation_period,
        residual_harmonic_support=residual_harmonic_support,
        lag_harmonic_support=lag_harmonic_support,
    )


@dataclass(frozen=True, slots=True)
class ResidualPhaseDistanceProfile:
    """Exact reference-free Frobenius geometry of phase-selected transitions."""

    clock_modulus: int
    squared_distances: Matrix
    tick_classes: tuple[int, ...]
    class_count: int
    behavioral_period: int
    lag_mean_squared_distance: tuple[Fraction, ...]
    lag_distance_period: int
    lag_distance_harmonic_support: ExactHarmonicSupport


def residual_phase_distance_profile(
    residual_profile: CouplingResidualPhaseProfile,
) -> ResidualPhaseDistanceProfile:
    """Build d^2(t,s)=||R_t-R_s||_F^2 and recover the finite behavior quotient."""

    kernel_profile = residual_phase_kernel_profile(
        residual_profile,
    )
    kernel = kernel_profile.kernel
    clock = kernel_profile.clock_modulus

    squared_distances: Matrix = tuple(
        tuple(
            kernel[left][left]
            + kernel[right][right]
            - 2 * kernel[left][right]
            for right in range(clock)
        )
        for left in range(clock)
    )

    for row in squared_distances:
        for value in row:
            if _exact_fraction(value) < 0:
                raise RuntimeError(
                    "squared residual distance became negative"
                )

    class_representatives: list[int] = []
    tick_classes: list[int] = []

    for tick in range(clock):
        class_id = next(
            (
                index
                for index, representative in enumerate(class_representatives)
                if squared_distances[tick][representative] == 0
            ),
            None,
        )
        if class_id is None:
            class_id = len(class_representatives)
            class_representatives.append(tick)
        tick_classes.append(class_id)

    for left in range(clock):
        for right in range(clock):
            same_class = tick_classes[left] == tick_classes[right]
            if (squared_distances[left][right] == 0) != same_class:
                raise RuntimeError(
                    "zero-distance relation failed to match behavior partition"
                )

    behavioral_period = clock
    for candidate in range(1, clock + 1):
        if clock % candidate:
            continue
        if all(
            squared_distances[tick][
                (tick + candidate) % clock
            ] == 0
            for tick in range(clock)
        ):
            behavioral_period = candidate
            break

    if behavioral_period != residual_profile.minimal_period:
        raise RuntimeError(
            "distance-derived behavioral period must equal directed residual period"
        )

    lag_mean_squared_distance = tuple(
        sum(
            squared_distances[tick][
                (tick + lag) % clock
            ]
            for tick in range(clock)
        )
        / clock
        for lag in range(clock)
    )
    lag_distance_period = _minimal_period_sequence(
        lag_mean_squared_distance,
    )

    if lag_distance_period != behavioral_period:
        raise RuntimeError(
            "lag-distance period must equal behavioral period"
        )

    expected_lag_distance = tuple(
        2 * (
            kernel_profile.lag_autocorrelation[0]
            - kernel_profile.lag_autocorrelation[lag]
        )
        for lag in range(clock)
    )
    if lag_mean_squared_distance != expected_lag_distance:
        raise RuntimeError(
            "lag-distance/autocorrelation identity failed"
        )

    lag_distance_harmonic_support = exact_matrix_harmonic_support(
        tuple(
            ((value,),)
            for value in lag_mean_squared_distance
        )
    )

    residual_dynamic_support = tuple(
        harmonic
        for harmonic in kernel_profile.residual_harmonic_support.lifted_clock_indices
        if harmonic != 0
    )
    expected_distance_support = (
        ()
        if behavioral_period == 1
        else tuple(
            sorted(
                {
                    0,
                    *residual_dynamic_support,
                }
            )
        )
    )
    if (
        lag_distance_harmonic_support.lifted_clock_indices
        != expected_distance_support
    ):
        raise RuntimeError(
            "lag-distance support must equal DC plus non-zero residual support"
        )

    return ResidualPhaseDistanceProfile(
        clock_modulus=clock,
        squared_distances=squared_distances,
        tick_classes=tuple(tick_classes),
        class_count=len(class_representatives),
        behavioral_period=behavioral_period,
        lag_mean_squared_distance=lag_mean_squared_distance,
        lag_distance_period=lag_distance_period,
        lag_distance_harmonic_support=lag_distance_harmonic_support,
    )


@dataclass(frozen=True, slots=True)
class ResidualCenteredGeometryProfile:
    """Exact reference-free Euclidean geometry of the residual phase orbit."""

    clock_modulus: int
    centered_gram: Matrix
    exact_affine_rank: int
    squared_radii: tuple[Fraction, ...]
    mean_squared_radius: Fraction
    centered_harmonic_support: ExactHarmonicSupport


def residual_centered_geometry_profile(
    residual_profile: CouplingResidualPhaseProfile,
) -> ResidualCenteredGeometryProfile:
    """Double-center exact squared residual distances.

    For r_t = vec(R_t), this returns the Gram matrix of
    r_t - mean_s r_s.  It is invariant under adding one common matrix to every
    residual, hence under replacement of the fixed reference transition.
    """

    distance = residual_phase_distance_profile(
        residual_profile,
    )
    squared = distance.squared_distances
    clock = int(distance.clock_modulus)

    row_means = tuple(
        sum(
            _exact_fraction(value)
            for value in row
        )
        / clock
        for row in squared
    )
    grand_mean = (
        sum(row_means, Fraction(0, 1))
        / clock
    )

    half = Fraction(1, 2)
    centered_gram: Matrix = tuple(
        tuple(
            -half
            * (
                _exact_fraction(squared[left][right])
                - row_means[left]
                - row_means[right]
                + grand_mean
            )
            for right in range(clock)
        )
        for left in range(clock)
    )

    if transpose(centered_gram) != centered_gram:
        raise RuntimeError(
            "centered residual Gram lost exact symmetry"
        )

    row_sums = tuple(
        sum(
            _exact_fraction(value)
            for value in row
        )
        for row in centered_gram
    )
    if any(value != 0 for value in row_sums):
        raise RuntimeError(
            "centered residual Gram must annihilate the constant vector"
        )

    squared_radii = tuple(
        _exact_fraction(centered_gram[index][index])
        for index in range(clock)
    )
    if any(value < 0 for value in squared_radii):
        raise RuntimeError(
            "centered residual squared radius became negative"
        )

    blocks = _validate_exact_square_matrix_field(
        residual_profile.phase_blocks,
    )
    dimension = len(blocks[0])
    mean_block: Matrix = tuple(
        tuple(
            sum(
                blocks[phase][row][column]
                for phase in range(clock)
            )
            / clock
            for column in range(dimension)
        )
        for row in range(dimension)
    )
    centered_blocks = tuple(
        matrix_subtract(
            block,
            mean_block,
        )
        for block in blocks
    )
    centered_harmonic_support = exact_matrix_harmonic_support(
        centered_blocks,
    )
    residual_harmonic_support = exact_matrix_harmonic_support(
        blocks,
    )
    expected_centered_support = tuple(
        harmonic
        for harmonic in residual_harmonic_support.lifted_clock_indices
        if harmonic != 0
    )
    if (
        centered_harmonic_support.lifted_clock_indices
        != expected_centered_support
    ):
        raise RuntimeError(
            "centered residual support must equal non-zero residual support"
        )

    return ResidualCenteredGeometryProfile(
        clock_modulus=clock,
        centered_gram=centered_gram,
        exact_affine_rank=_exact_matrix_rank(
            centered_gram,
        ),
        squared_radii=squared_radii,
        mean_squared_radius=(
            sum(squared_radii, Fraction(0, 1))
            / clock
        ),
        centered_harmonic_support=centered_harmonic_support,
    )


@dataclass(frozen=True, slots=True)
class ResidualInformationHierarchyReport:
    """Cross-validated hierarchy of exact residual information projections."""

    clock_modulus: int
    state_count: int
    residual_period: int
    relational_gram: ResidualRelationalGramProfile
    phase_kernel: ResidualPhaseKernelProfile
    phase_distance: ResidualPhaseDistanceProfile
    centered_geometry: ResidualCenteredGeometryProfile
    orientation_spectrum: MultiLagOrientationSpectrum | None


def residual_information_hierarchy_report(
    residual_profile: CouplingResidualPhaseProfile,
) -> ResidualInformationHierarchyReport:
    """Build and cross-check all exact residual geometry projections."""

    relational = residual_relational_gram_profile(
        residual_profile,
    )
    kernel = residual_phase_kernel_profile(
        residual_profile,
    )
    distance = residual_phase_distance_profile(
        residual_profile,
    )
    centered = residual_centered_geometry_profile(
        residual_profile,
    )
    orientation = (
        multi_lag_orientation_spectrum(
            residual_profile,
        )
        if residual_profile.clock_modulus > 1
        else None
    )

    clock = int(residual_profile.clock_modulus)
    state_count = int(residual_profile.state_count)

    traced_kernel: Matrix = tuple(
        tuple(
            sum(
                relational.cross_blocks[left][right][index][index]
                for index in range(state_count)
            )
            for right in range(clock)
        )
        for left in range(clock)
    )
    if traced_kernel != kernel.kernel:
        raise RuntimeError(
            "phase kernel must equal block traces of residual relational Gram"
        )

    reconstructed_distance: Matrix = tuple(
        tuple(
            kernel.kernel[left][left]
            + kernel.kernel[right][right]
            - 2 * kernel.kernel[left][right]
            for right in range(clock)
        )
        for left in range(clock)
    )
    if reconstructed_distance != distance.squared_distances:
        raise RuntimeError(
            "residual distances must reconstruct exactly from phase kernel"
        )

    row_means = tuple(
        sum(
            _exact_fraction(value)
            for value in row
        )
        / clock
        for row in kernel.kernel
    )
    grand_mean = (
        sum(row_means, Fraction(0, 1))
        / clock
    )
    centered_from_kernel: Matrix = tuple(
        tuple(
            _exact_fraction(kernel.kernel[left][right])
            - row_means[left]
            - row_means[right]
            + grand_mean
            for right in range(clock)
        )
        for left in range(clock)
    )
    if centered_from_kernel != centered.centered_gram:
        raise RuntimeError(
            "centered geometry must equal centered phase kernel"
        )

    if kernel.lag_autocorrelation_period != residual_profile.minimal_period:
        raise RuntimeError(
            "phase-kernel lag period must equal residual period"
        )
    if distance.behavioral_period != residual_profile.minimal_period:
        raise RuntimeError(
            "distance behavior period must equal residual period"
        )
    if distance.lag_distance_period != residual_profile.minimal_period:
        raise RuntimeError(
            "lag-distance period must equal residual period"
        )

    if relational.exact_rank > state_count:
        raise RuntimeError(
            "matrix relational-Gram rank exceeds residual row dimension"
        )
    if kernel.exact_rank > state_count * state_count:
        raise RuntimeError(
            "phase-kernel rank exceeds vectorized residual dimension"
        )
    if centered.exact_affine_rank > kernel.exact_rank:
        raise RuntimeError(
            "centered affine rank exceeds uncentered phase-kernel rank"
        )

    if orientation is not None:
        if residual_profile.minimal_period % orientation.orientation_family_period:
            raise RuntimeError(
                "orientation lag-family period must divide residual period"
            )

    return ResidualInformationHierarchyReport(
        clock_modulus=clock,
        state_count=state_count,
        residual_period=residual_profile.minimal_period,
        relational_gram=relational,
        phase_kernel=kernel,
        phase_distance=distance,
        centered_geometry=centered,
        orientation_spectrum=orientation,
    )


@dataclass(frozen=True, slots=True)
class ReferenceFreeBehaviorClass:
    class_id: int
    ticks: tuple[int, ...]
    count: int
    mass: Fraction


@dataclass(frozen=True, slots=True)
class ReferenceFreeBehaviorEdge:
    source_class: int
    target_class: int
    count: int
    mass: Fraction


@dataclass(frozen=True, slots=True)
class ReferenceFreeBehaviorQuotient:
    """Behavior quotient reconstructed from residual distance geometry only."""

    clock_modulus: int
    classes: tuple[ReferenceFreeBehaviorClass, ...]
    edges: tuple[ReferenceFreeBehaviorEdge, ...]
    tick_classes: tuple[int, ...]
    behavioral_period: int

    @property
    def class_count(self) -> int:
        return len(self.classes)

    @property
    def class_collision_probability(self) -> Fraction:
        return sum(
            (behavior_class.mass * behavior_class.mass for behavior_class in self.classes),
            Fraction(0, 1),
        )

    @property
    def effective_behavior_count(self) -> Fraction:
        collision = self.class_collision_probability
        return Fraction(1, 1) / collision


def reference_free_behavior_quotient(
    residual_profile: CouplingResidualPhaseProfile,
) -> ReferenceFreeBehaviorQuotient:
    """Recover unlabeled behavior classes and phase adjacency from exact distances.

    This quotient contains tick classes, masses, and class-transition counts.
    It intentionally does not recover operator-word labels or permutations.
    """

    distance = residual_phase_distance_profile(
        residual_profile,
    )
    clock = int(distance.clock_modulus)
    tick_classes = distance.tick_classes

    class_ticks: dict[int, list[int]] = {}
    for tick, class_id in enumerate(tick_classes):
        class_ticks.setdefault(class_id, []).append(tick)

    classes = tuple(
        ReferenceFreeBehaviorClass(
            class_id=class_id,
            ticks=tuple(class_ticks[class_id]),
            count=len(class_ticks[class_id]),
            mass=Fraction(
                len(class_ticks[class_id]),
                clock,
            ),
        )
        for class_id in sorted(class_ticks)
    )

    edge_counts: dict[tuple[int, int], int] = {}
    for tick in range(clock):
        edge = (
            tick_classes[tick],
            tick_classes[(tick + 1) % clock],
        )
        edge_counts[edge] = edge_counts.get(edge, 0) + 1

    edges = tuple(
        ReferenceFreeBehaviorEdge(
            source_class=source,
            target_class=target,
            count=count,
            mass=Fraction(count, clock),
        )
        for (source, target), count in sorted(edge_counts.items())
    )

    return ReferenceFreeBehaviorQuotient(
        clock_modulus=clock,
        classes=classes,
        edges=edges,
        tick_classes=tick_classes,
        behavioral_period=distance.behavioral_period,
    )
