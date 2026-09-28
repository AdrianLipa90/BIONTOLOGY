from biontology.control import MatchedPhaseWordController, PhaseOrderBinding
from biontology.core import Operator, Relation, RelationalState
from biontology.experiments import run_matched_permutation_experiment
from biontology.phase import PhaseChannel, RelationalPhaseLaw


def base_state() -> RelationalState:
    return RelationalState(
        frozenset({"a", "b"}),
        frozenset({Relation("a", "b", "next")}),
    )


def add_copy(state: RelationalState) -> RelationalState:
    nodes = set(state.nodes)
    nodes.add("a2")
    relations = set(state.relations)
    relations.add(Relation("a", "a2", "copy"))
    return RelationalState(frozenset(nodes), frozenset(relations), state.history)


def redirect_if_copy_exists(state: RelationalState) -> RelationalState:
    if "a2" not in state.nodes:
        return state
    relations = {
        relation
        for relation in state.relations
        if not (relation.source == "a" and relation.label == "next")
    }
    relations.add(Relation("a2", "b", "next"))
    return RelationalState(state.nodes, frozenset(relations), state.history)


def remove_copy_relation(state: RelationalState) -> RelationalState:
    relations = {
        relation
        for relation in state.relations
        if relation.label != "copy"
    }
    return RelationalState(state.nodes, frozenset(relations), state.history)


D = Operator("D", add_copy)
T = Operator("T", redirect_if_copy_exists)
C = Operator("C", remove_copy_relation)


def controller() -> MatchedPhaseWordController:
    law = RelationalPhaseLaw(
        (
            PhaseChannel("d-channel", 4, target=0),
            PhaseChannel("t-channel", 6, target=5),
            PhaseChannel("c-channel", 5, target=2),
        )
    )
    return MatchedPhaseWordController(
        law,
        (
            PhaseOrderBinding(D, 0),
            PhaseOrderBinding(T, 1),
            PhaseOrderBinding(C, 2),
        ),
    )


def relation_count(state: RelationalState) -> float:
    return float(len(state.relations))


def test_exhaustive_matched_null_can_show_phase_is_not_best():
    ctrl = controller()
    observation = ctrl.law.observe(5)

    experiment = run_matched_permutation_experiment(
        base_state(),
        ctrl,
        observation,
        metric_name="relation_count",
        score=relation_count,
        higher_is_better=True,
    )

    assert len(experiment.outcomes) == 6
    assert experiment.phase_permutation == (1, 0, 2)
    assert experiment.phase_score == 1.0
    assert experiment.controls_better_than_phase == 3
    assert experiment.controls_equal_to_phase == 2
    assert experiment.controls_worse_than_phase == 0
    assert experiment.phase_is_unique_optimum is False


def test_same_phase_order_can_be_tied_optimum_under_predeclared_inverse_metric():
    ctrl = controller()
    observation = ctrl.law.observe(5)

    experiment = run_matched_permutation_experiment(
        base_state(),
        ctrl,
        observation,
        metric_name="relation_count_minimize",
        score=relation_count,
        higher_is_better=False,
    )

    assert experiment.controls_better_than_phase == 0
    assert experiment.controls_equal_to_phase == 2
    assert experiment.controls_worse_than_phase == 3
    assert experiment.phase_is_unique_optimum is False


def test_experiment_rejects_factorial_space_above_guard():
    ctrl = controller()
    observation = ctrl.law.observe(5)

    try:
        run_matched_permutation_experiment(
            base_state(),
            ctrl,
            observation,
            metric_name="relation_count",
            score=relation_count,
            higher_is_better=True,
            max_permutations=5,
        )
    except ValueError as exc:
        assert "limit is 5" in str(exc)
    else:
        raise AssertionError("permutation guard must fail closed")


def test_experiment_rejects_nonfinite_metric():
    ctrl = controller()
    observation = ctrl.law.observe(5)

    try:
        run_matched_permutation_experiment(
            base_state(),
            ctrl,
            observation,
            metric_name="bad",
            score=lambda _: float("nan"),
            higher_is_better=True,
        )
    except ValueError as exc:
        assert "finite" in str(exc)
    else:
        raise AssertionError("nonfinite score must fail closed")
