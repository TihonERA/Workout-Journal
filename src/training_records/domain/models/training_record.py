from dataclasses import dataclass
from typing import Self
from uuid import UUID

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.training_records.domain.models.exercise_record import ExerciseRecord
from src.training_records.domain.models.set_record import SetRecord
from src.training_records.domain.value_objects.performed_exercise import (
    PerformedExercise,
)
from src.training_records.domain.value_objects.time_period import TimePeriod
from src.training_records.domain.value_objects.workout_exercise import WorkoutExercise
from src.training_records.domain.value_objects.workout_reference import WorkoutReference


@dataclass
class TrainingRecord:
    id: UUID
    user_id: UUID
    workout_reference: WorkoutReference | None
    name: EntityTitle
    period: TimePeriod
    exercise_records: list[ExerciseRecord]

    @classmethod
    def create_standalone(
        cls,
        id: UUID,
        user_id: UUID,
        name: EntityTitle,
        period: TimePeriod,
        performed_exercises: list[PerformedExercise],
    ) -> Self:
        exercise_records = []

        for exercise in performed_exercises:

            sets = []
            for set in exercise.sets:
                set_record = SetRecord(
                    id=None,
                    set_number=set.set_number,
                    reps=set.reps,
                    weight=set.weight,
                    time_for_set_in_seconds=set.time_for_set_in_seconds,
                )
                sets.append(set_record)

            exercise_record = ExerciseRecord(
                id=None,
                training_record_id=id,
                exercise_id=exercise.exercise_id,
                exercise_order=exercise.exercise_order,
                sets=sets,
            )

            exercise_records.append(exercise_record)

        return cls(
            id=id,
            user_id=user_id,
            name=name,
            workout_reference=None,
            period=period,
            exercise_records=exercise_records,
        )

    @classmethod
    def create_for_workout(
        cls,
        id: UUID,
        user_id: UUID,
        workout_reference: WorkoutReference,
        name: EntityTitle,
        period: TimePeriod,
        workout_exercises: list[WorkoutExercise],
        performed_exercises: list[PerformedExercise],
    ) -> Self: ...
