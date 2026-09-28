from biontology.core import Relation, RelationalState, structural_signature
from biontology.morphism import validate_finite_relational_morphism


S0 = RelationalState(
    frozenset({0, 1}),
    frozenset({Relation(0, 1, "link")}),
)
S1 = RelationalState(
    frozenset({0, 1}),
    frozenset({Relation(1, 0, "link")}),
)

T0 = RelationalState(
    frozenset({"a", "b"}),
    frozenset({Relation("a", "b", "link")}),
)
T1 = RelationalState(
    frozenset({"a", "b"}),
    frozenset({Relation("b", "a", "link")}),
)

SOURCE = (S0, S1)
TARGET = (T0, T1)

NODE_MAP = {0: "a", 1: "b"}
INVERSE_NODE_MAP = {"a": 0, "b": 1}


def source_flip(state: RelationalState) -> RelationalState:
    return S1 if structural_signature(state) == structural_signature(S0) else S0


def target_flip(state: RelationalState) -> RelationalState:
    return T1 if structural_signature(state) == structural_signature(T0) else T0


def forward(state: RelationalState) -> RelationalState:
    return T0 if structural_signature(state) == structural_signature(S0) else T1


def inverse(state: RelationalState) -> RelationalState:
    return S0 if structural_signature(state) == structural_signature(T0) else S1


def test_finite_relational_isomorphism_passes_structure_and_dynamics():
    report = validate_finite_relational_morphism(
        SOURCE,
        TARGET,
        {"flip": source_flip},
        {"flip": target_flip},
        forward,
        node_map=NODE_MAP,
        inverse=inverse,
        inverse_node_map=INVERSE_NODE_MAP,
    )

    assert report.failures == ()
    assert report.operator_report.isomorphism_passed
    assert report.relation_homomorphism_passed
    assert report.node_map_injective
    assert report.node_map_surjective
    assert report.inverse_node_roundtrip is True
    assert report.isomorphism_passed


def test_operator_isomorphism_does_not_override_relation_failure():
    bad_t0 = RelationalState(
        frozenset({"a", "b"}),
        frozenset({Relation("a", "b", "other")}),
    )
    bad_t1 = RelationalState(
        frozenset({"a", "b"}),
        frozenset({Relation("b", "a", "other")}),
    )
    target = (bad_t0, bad_t1)

    def bad_forward(state: RelationalState) -> RelationalState:
        return bad_t0 if structural_signature(state) == structural_signature(S0) else bad_t1

    def bad_inverse(state: RelationalState) -> RelationalState:
        return S0 if structural_signature(state) == structural_signature(bad_t0) else S1

    def bad_flip(state: RelationalState) -> RelationalState:
        return bad_t1 if structural_signature(state) == structural_signature(bad_t0) else bad_t0

    report = validate_finite_relational_morphism(
        SOURCE,
        target,
        {"flip": source_flip},
        {"flip": bad_flip},
        bad_forward,
        node_map=NODE_MAP,
        inverse=bad_inverse,
        inverse_node_map=INVERSE_NODE_MAP,
    )

    assert report.operator_report.isomorphism_passed
    assert report.relation_homomorphism_passed is False
    assert report.isomorphism_passed is False
    assert any(failure.kind == "relation_preservation" for failure in report.failures)


def test_relational_embedding_can_land_in_larger_target_node_universe():
    u0 = RelationalState(
        frozenset({"a", "b", "c"}),
        frozenset({Relation("a", "b", "link")}),
    )
    u1 = RelationalState(
        frozenset({"a", "b", "c"}),
        frozenset({Relation("b", "a", "link")}),
    )
    target = (u0, u1)

    def u_forward(state: RelationalState) -> RelationalState:
        return u0 if structural_signature(state) == structural_signature(S0) else u1

    def u_flip(state: RelationalState) -> RelationalState:
        return u1 if structural_signature(state) == structural_signature(u0) else u0

    report = validate_finite_relational_morphism(
        SOURCE,
        target,
        {"flip": source_flip},
        {"flip": u_flip},
        u_forward,
        node_map=NODE_MAP,
    )

    assert report.homomorphism_passed
    assert report.embedding_passed
    assert report.node_map_injective
    assert report.node_map_surjective is False
    assert report.isomorphism_passed is False


def test_reverse_relation_preservation_blocks_false_isomorphism():
    v0 = RelationalState(
        frozenset({"a", "b"}),
        frozenset({
            Relation("a", "b", "link"),
            Relation("b", "a", "extra"),
        }),
    )
    v1 = RelationalState(
        frozenset({"a", "b"}),
        frozenset({
            Relation("b", "a", "link"),
            Relation("a", "b", "extra"),
        }),
    )
    target = (v0, v1)

    def v_forward(state: RelationalState) -> RelationalState:
        return v0 if structural_signature(state) == structural_signature(S0) else v1

    def v_inverse(state: RelationalState) -> RelationalState:
        return S0 if structural_signature(state) == structural_signature(v0) else S1

    def v_flip(state: RelationalState) -> RelationalState:
        return v1 if structural_signature(state) == structural_signature(v0) else v0

    report = validate_finite_relational_morphism(
        SOURCE,
        target,
        {"flip": source_flip},
        {"flip": v_flip},
        v_forward,
        node_map=NODE_MAP,
        inverse=v_inverse,
        inverse_node_map=INVERSE_NODE_MAP,
    )

    assert report.operator_report.isomorphism_passed
    assert report.relation_homomorphism_passed
    assert report.node_map_injective
    assert report.node_map_surjective
    assert report.inverse_node_roundtrip is True
    assert report.isomorphism_passed is False
    assert any(
        failure.kind == "reverse_relation_preservation"
        for failure in report.failures
    )
