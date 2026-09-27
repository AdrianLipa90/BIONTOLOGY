from biontology.core import (
    Operator,
    Relation,
    RelationalState,
    apply_word,
    has_path_memory,
    preserves_relations,
)


def base_state() -> RelationalState:
    return RelationalState(
        frozenset({"a", "b", "c"}),
        frozenset({Relation("a", "b", "next"), Relation("b", "c", "next")}),
    )


def invert(state: RelationalState) -> RelationalState:
    rel = frozenset(
        Relation(r.target, r.source, r.label, -r.orientation)
        for r in state.relations
    )
    return RelationalState(state.nodes, rel, state.history)


def duplicate_a(state: RelationalState) -> RelationalState:
    nodes = set(state.nodes)
    nodes.add("a2")
    rel = set(state.relations)
    rel.add(Relation("a", "a2", "duplicate"))
    return RelationalState(frozenset(nodes), frozenset(rel), state.history)


def redirect_a_to_copy(state: RelationalState) -> RelationalState:
    if "a2" not in state.nodes:
        return state
    rel = {r for r in state.relations if not (r.source == "a" and r.label == "next")}
    rel.add(Relation("a2", "b", "next"))
    return RelationalState(state.nodes, frozenset(rel), state.history)


def test_history_is_append_only_under_word_application():
    D = Operator("D", duplicate_a)
    I = Operator("I", invert)
    out = apply_word(base_state(), (D, I))
    assert out.history == ("D", "I")


def test_noncommuting_order_creates_path_memory():
    D = Operator("D", duplicate_a)
    T = Operator("T", redirect_a_to_copy)
    assert has_path_memory(base_state(), D, T) is True


def test_relation_preserving_embedding():
    source = base_state()
    target = RelationalState(
        frozenset({1, 2, 3, 4}),
        frozenset({Relation(1, 2, "next"), Relation(2, 3, "next"), Relation(3, 4, "extra")}),
    )
    assert preserves_relations(source, target, {"a": 1, "b": 2, "c": 3})


def test_missing_relation_breaks_embedding():
    source = base_state()
    target = RelationalState(frozenset({1, 2, 3}), frozenset())
    assert not preserves_relations(source, target, {"a": 1, "b": 2, "c": 3})