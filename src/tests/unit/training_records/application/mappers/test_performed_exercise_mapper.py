from src.training_records.application.dto import (
    PerformedExerciseInput,
    PerformedSetInput,
)
from src.training_records.application.mappers.performed_exercise_mapper import (
    PerformedExerciseMapper,
)
from src.training_records.domain.value_objects.performed_exercise import (
    PerformedExercise,
)
from src.training_records.domain.value_objects.performed_sets import PerformedSet


def test_success() -> None:
    exercise_id = 1
    exercise_order = 1
    set_number = 1
    performed_set_input = PerformedSetInput(set_number=set_number)
    performed_exercise_inputs = PerformedExerciseInput(
        exercise_id=exercise_id,
        exercise_order=exercise_order,
        sets=[performed_set_input],
    )
    expected = PerformedExercise(
        exercise_id=exercise_id,
        exercise_order=exercise_order,
        sets=[PerformedSet(set_number=set_number)],
    )

    result = PerformedExerciseMapper.to_domain(
        performed_exercise_inputs=[performed_exercise_inputs]
    )

    assert len(result) == 1
    performed_exercise = result[0]
    assert isinstance(performed_exercise, PerformedExercise)
    assert performed_exercise == expected
