from biontology.morphism import validate_finite_operator_morphism


SOURCE = (0, 1, 2, 3)
TARGET = ("a", "b", "c", "d")

FORWARD = dict(zip(SOURCE, TARGET)).__getitem__
INVERSE = dict(zip(TARGET, SOURCE)).__getitem__


def source_step(x: int) -> int:
    return (x + 1) % 4


def source_flip(x: int) -> int:
    return (-x) % 4


def target_step(x: str) -> str:
    i = TARGET.index(x)
    return TARGET[(i + 1) % 4]


def target_flip(x: str) -> str:
    i = TARGET.index(x)
    return TARGET[(-i) % 4]


def test_finite_operator_isomorphism_passes_exact_commuting_diagram():
    report = validate_finite_operator_morphism(
        SOURCE,
        TARGET,
        {"step": source_step, "flip": source_flip},
        {"step": target_step, "flip": target_flip},
        FORWARD,
        source_key=lambda x: x,
        target_key=lambda x: x,
        inverse=INVERSE,
    )

    assert report.failures == ()
    assert report.homomorphism_passed
    assert report.embedding_passed
    assert report.bijective_homomorphism_passed
    assert report.isomorphism_passed


def test_bijective_map_fails_when_operator_diagram_does_not_commute():
    def wrong_target_step(x: str) -> str:
        i = TARGET.index(x)
        return TARGET[(i + 2) % 4]

    report = validate_finite_operator_morphism(
        SOURCE,
        TARGET,
        {"step": source_step},
        {"step": wrong_target_step},
        FORWARD,
        source_key=lambda x: x,
        target_key=lambda x: x,
        inverse=INVERSE,
    )

    assert report.injective
    assert report.surjective
    assert report.inverse_roundtrip is True
    assert report.homomorphism_passed is False
    assert report.isomorphism_passed is False
    assert any(failure.kind == "commuting" for failure in report.failures)


def test_commuting_noninjective_map_is_not_embedding_or_isomorphism():
    source = (0, 1)
    target = ("x",)

    report = validate_finite_operator_morphism(
        source,
        target,
        {"id": lambda x: x},
        {"id": lambda x: x},
        lambda _: "x",
        source_key=lambda x: x,
        target_key=lambda x: x,
    )

    assert report.homomorphism_passed
    assert report.injective is False
    assert report.surjective
    assert report.embedding_passed is False
    assert report.isomorphism_passed is False
    assert any(failure.kind == "injectivity" for failure in report.failures)


def test_domain_closure_failure_blocks_homomorphism_claim():
    report = validate_finite_operator_morphism(
        (0, 1),
        ("0", "1"),
        {"next": lambda x: x + 1},
        {"next": lambda x: str(int(x) + 1)},
        lambda x: str(x),
        source_key=lambda x: x,
        target_key=lambda x: x,
    )

    assert report.homomorphism_passed is False
    assert any(failure.kind == "source_domain" for failure in report.failures)
    assert any(failure.kind == "target_domain" for failure in report.failures)


def test_operator_signature_mismatch_fails_closed():
    report = validate_finite_operator_morphism(
        (0,),
        ("x",),
        {"left": lambda x: x},
        {"right": lambda x: x},
        lambda _: "x",
        source_key=lambda x: x,
        target_key=lambda x: x,
    )

    assert report.homomorphism_passed is False
    assert any(failure.kind == "operator_signature" for failure in report.failures)


def test_bijective_homomorphism_without_declared_inverse_is_not_promoted():
    report = validate_finite_operator_morphism(
        SOURCE,
        TARGET,
        {"step": source_step},
        {"step": target_step},
        FORWARD,
        source_key=lambda x: x,
        target_key=lambda x: x,
    )

    assert report.bijective_homomorphism_passed
    assert report.inverse_roundtrip is None
    assert report.isomorphism_passed is False



def test_duplicate_canonical_domain_keys_fail_closed():
    report = validate_finite_operator_morphism(
        (0, 2),
        ("x", "y"),
        {"id": lambda x: x},
        {"id": lambda x: x},
        lambda x: "x" if x == 0 else "y",
        source_key=lambda x: x % 2,
        target_key=lambda x: x,
    )

    assert report.homomorphism_passed is False
    assert any(failure.kind == "source_duplicate" for failure in report.failures)
