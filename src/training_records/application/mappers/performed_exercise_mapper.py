from src.training_records.application.dto import (
    PerformedExerciseInput,
    PerformedSetInput,
)
from src.training_records.domain.value_objects.performed_exercise import (
    PerformedExercise,
)
from src.training_records.domain.value_objects.performed_sets import PerformedSet


class PerformedExerciseMapper:
    @staticmethod
    def _to_set(performed_set_input: PerformedSetInput) -> PerformedSet:
        return PerformedSet(
            set_number=performed_set_input.set_number,
            reps=performed_set_input.reps,
            weight=performed_set_input.weight,
            time_for_set_in_seconds=performed_set_input.time_for_set_in_seconds,
        )

    @staticmethod
    def _to_sets(performed_sets_input: list[PerformedSetInput]) -> list[PerformedSet]:
        return [PerformedExerciseMapper._to_set(s) for s in performed_sets_input]

    @staticmethod
    def _to_performed_exercise(
        performed_exercise_input: PerformedExerciseInput,
    ) -> PerformedExercise:
        return PerformedExercise(
            exercise_id=performed_exercise_input.exercise_id,
            exercise_order=performed_exercise_input.exercise_order,
            sets=PerformedExerciseMapper._to_sets(
                performed_sets_input=performed_exercise_input.sets
            ),
        )

    @staticmethod
    def to_domain(
        performed_exercise_inputs: list[PerformedExerciseInput],
    ) -> list[PerformedExercise]:
        return [
            PerformedExerciseMapper._to_performed_exercise(e)
            for e in performed_exercise_inputs
        ]
