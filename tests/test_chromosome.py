from biontology.chromosome import (
    Chromosome,
    Segment,
    commuting_diagram_holds,
    decode_chromosome,
    encode_chromosome,
    lift_chromosome_operator,
    unique_word_outcomes,
)


def fixture():
    source = Chromosome(tuple(Segment(x) for x in ("a", "b", "c", "d")))
    donor = Chromosome(tuple(Segment(x) for x in ("u", "v", "w", "x")))
    D = lambda c: c.duplicate(0, tag="d0")
    I = lambda c: c.invert(0, 2)
    T = lambda c: c.translocate(len(c.segments) - 1, 0)
    R = lambda c: c.recombine(donor, left_cut=2, right_cut=1, tag="r0")
    return source, {"D": D, "I": I, "T": T, "R": R}


def test_reference_encoding_is_bijective_on_fixture_domain():
    source, _ = fixture()
    assert decode_chromosome(encode_chromosome(source)) == source


def test_each_DITR_operator_commutes_with_relational_encoding():
    source, ops = fixture()
    for name, transform in ops.items():
        lifted = lift_chromosome_operator(name, transform)
        assert commuting_diagram_holds(source, transform, lifted)


def test_all_24_orders_are_executable_and_not_all_equivalent():
    source, ops = fixture()
    outcomes = unique_word_outcomes(source, tuple(ops.items()))
    assert 1 < len(outcomes) <= 24


def test_inversion_changes_orientation_and_order():
    source, ops = fixture()
    out = ops["I"](source)
    assert tuple((s.identity, s.orientation) for s in out.segments[:2]) == (("b", -1), ("a", -1))