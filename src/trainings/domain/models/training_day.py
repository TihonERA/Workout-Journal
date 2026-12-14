from dataclasses import dataclass

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.trainings.domain.exceptions.day_exercise import (
    DayExerciseNotFound,
    DayExerciseOrderIntegrityError,
)
from src.trainings.domain.exceptions.training_day import TrainingDayIdentityMissingError
from src.trainings.domain.models.day_exercise import DayExercise
from src.trainings.domain.value_objects.day_order import DayOrder
from src.trainings.domain.value_objects.exercise_order import ExerciseOrder


@dataclass
class TrainingDay:
    id: int | None
    workout_id: int
    name: EntityTitle
    day_order: DayOrder
    day_exercises: list[DayExercise]

    def _sort_day_exercises_by_order(self) -> None:
        self.day_exercises.sort(key=lambda x: x.exercise_order.value)

    def _validate_exercise_order_in_sorted_day_exercises(
        self, exercise_order: int, max_allowed: int
    ) -> None:
        if not (1 <= exercise_order <= max_allowed):
            raise DayExerciseOrderIntegrityError(exercise_order=exercise_order)

    def _validate_exercise_order_for_add(self, exercise_order: int) -> None:
        self._validate_exercise_order_in_sorted_day_exercises(
            exercise_order=exercise_order, max_allowed=len(self.day_exercises) + 1
        )

    def _validate_exercise_order_for_update(self, exercise_order: int) -> None:
        self._validate_exercise_order_in_sorted_day_exercises(
            exercise_order=exercise_order, max_allowed=len(self.day_exercises)
        )

    def _reorder(self) -> None:
        for order, day in enumerate(self.day_exercises, start=1):
            day.exercise_order = ExerciseOrder(order)

    @staticmethod
    def _to_list_index(exercise_order: int) -> int:
        return exercise_order - 1

    def add_exercise(self, exercise_id: int, exercise_order: int) -> None:
        if self.id is None:
            raise TrainingDayIdentityMissingError()

        self._sort_day_exercises_by_order()
        self._validate_exercise_order_for_add(exercise_order)

        exercise = DayExercise(
            day_id=self.id,
            exercise_id=exercise_id,
            exercise_order=ExerciseOrder(exercise_order),
        )

        insert_index = self._to_list_index(exercise_order=exercise_order)

        self.day_exercises.insert(insert_index, exercise)

        self._reorder()

    def _find_exercise(self, exercise_id: int) -> DayExercise:
        exercise = next(
            (e for e in self.day_exercises if e.exercise_id == exercise_id), None
        )

        if exercise is None:
            raise DayExerciseNotFound(exercise_id)

        return exercise

    def update_exercise(self, exercise_id: int, exercise_order: int) -> None:
        exercise = self._find_exercise(exercise_id)

        self._sort_day_exercises_by_order()
        self._validate_exercise_order_for_update(exercise_order)

        exercise.exercise_order = ExerciseOrder(exercise_order)

        self.day_exercises.remove(exercise)

        insert_index = self._to_list_index(exercise_order=exercise_order)
        self.day_exercises.insert(insert_index, exercise)

        self._reorder()

    def delete_exercise(self, exercise_id: int) -> None:
        self._sort_day_exercises_by_order()
        exercise = self._find_exercise(exercise_id)

        self.day_exercises.remove(exercise)

        self._reorder()
