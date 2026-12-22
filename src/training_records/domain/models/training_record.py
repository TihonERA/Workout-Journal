from dataclasses import dataclass
from typing import Self
from uuid import UUID

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.shared.domain.value_objects.exercise_order import ExerciseOrder
from src.training_records.domain.exceptions.training_record import (
    InvalidPerformedExercisesOrderError,
    TrainingRecordAccessDeniedError,
    TrainingRecordEmptyError,
    WorkoutExerciseMismatchErrorError,
)
from src.training_records.domain.models.exercise_record import ExerciseRecord
from src.training_records.domain.models.set_record import SetRecord
from src.training_records.domain.value_objects.performed_exercise import (
    PerformedExercise,
)
from src.training_records.domain.value_objects.performed_sets import PerformedSet
from src.training_records.domain.value_objects.reps import Reps
from src.training_records.domain.value_objects.set_number import SetNumber
from src.training_records.domain.value_objects.time_for_set_in_seconds import (
    TimeForSetInSeconds,
)
from src.training_records.domain.value_objects.time_period import TimePeriod
from src.training_records.domain.value_objects.weight import Weight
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

    def ensure_ownership(self, user_id: UUID) -> None:
        if self.user_id != user_id:
            raise TrainingRecordAccessDeniedError()

    @staticmethod
    def _build_set_record(performed_set: PerformedSet) -> SetRecord:
        return SetRecord(
            set_number=SetNumber(performed_set.set_number),
            reps=Reps(performed_set.reps) if performed_set.reps is not None else None,
            weight=(
                Weight(performed_set.weight)
                if performed_set.weight is not None
                else None
            ),
            time_for_set_in_seconds=(
                TimeForSetInSeconds(performed_set.time_for_set_in_seconds)
                if performed_set.time_for_set_in_seconds is not None
                else None
            ),
        )

    @classmethod
    def _build_exercise_record(
        cls, performed_exercise: PerformedExercise
    ) -> ExerciseRecord:
        return ExerciseRecord(
            exercise_id=performed_exercise.exercise_id,
            exercise_order=ExerciseOrder(value=performed_exercise.exercise_order),
            sets=[
                cls._build_set_record(performed_set=s) for s in performed_exercise.sets
            ],
        )

    @classmethod
    def _build_exercise_records(
        cls, performed_exercises: list[PerformedExercise]
    ) -> list[ExerciseRecord]:
        if not performed_exercises:
            raise TrainingRecordEmptyError()

        return [cls._build_exercise_record(e) for e in performed_exercises]

    @staticmethod
    def _validate_performed_exercises_order(
        performed_exercises: list[PerformedExercise],
    ) -> None:
        performed_exercises.sort(key=lambda x: x.exercise_order)
        is_sequential = all(
            expected_order == e.exercise_order
            for expected_order, e in enumerate(performed_exercises, start=1)
        )

        if not is_sequential:
            raise InvalidPerformedExercisesOrderError()

    @classmethod
    def create_standalone(
        cls,
        id: UUID,
        user_id: UUID,
        name: EntityTitle,
        period: TimePeriod,
        performed_exercises: list[PerformedExercise],
    ) -> Self:
        cls._validate_performed_exercises_order(performed_exercises=performed_exercises)

        return cls(
            id=id,
            user_id=user_id,
            name=name,
            workout_reference=None,
            period=period,
            exercise_records=cls._build_exercise_records(
                performed_exercises=performed_exercises
            ),
        )

    @staticmethod
    def _validate_matches_workout(
        workout_exercises: list[WorkoutExercise],
        performed_exercises: list[PerformedExercise],
    ) -> None:
        if len(workout_exercises) != len(performed_exercises):
            raise WorkoutExerciseMismatchErrorError()

        expected_pairs = {(e.exercise_id, e.exercise_order) for e in workout_exercises}
        actual_pairs = {(e.exercise_id, e.exercise_order) for e in performed_exercises}

        if expected_pairs != actual_pairs:
            raise WorkoutExerciseMismatchErrorError()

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
    ) -> Self:
        cls._validate_performed_exercises_order(performed_exercises=performed_exercises)
        cls._validate_matches_workout(
            workout_exercises=workout_exercises, performed_exercises=performed_exercises
        )
        return cls(
            id=id,
            user_id=user_id,
            name=name,
            workout_reference=workout_reference,
            period=period,
            exercise_records=cls._build_exercise_records(
                performed_exercises=performed_exercises
            ),
        )
