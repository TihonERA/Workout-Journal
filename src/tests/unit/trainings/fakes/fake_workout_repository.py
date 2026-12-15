from copy import deepcopy
from itertools import count

from src.trainings.application.exceptions.workout import (
    WorkoutConcurrencyError,
    WorkoutNotCreatedError,
)
from src.trainings.domain.models.day_exercise import DayExercise
from src.trainings.domain.models.training_day import TrainingDay
from src.trainings.domain.models.workout import Workout


class FakeWorkoutRepository:
    def __init__(self, storage: dict[int, Workout]) -> None:
        self._storage = storage
        self._workout_id_seq = count(1)
        self._day_id_seq = count(1)

    def _get_from_db(self, id: int) -> Workout | None:
        return self._storage.get(id, None)

    async def get(self, id: int) -> Workout | None:
        return deepcopy(self._get_from_db(id))

    async def create(self, workout: Workout) -> Workout:
        workout.id = next(self._workout_id_seq)

        self._storage[workout.id] = deepcopy(workout)
        return deepcopy(workout)

    def _sync_exercises(self, day_id: int, exercises: list[DayExercise]) -> None:
        for ex in exercises:
            ex.day_id = day_id

    def _sync_days(self, days: list[TrainingDay]) -> None:
        for day in days:
            if day.id is None:
                day.id = next(self._day_id_seq)
                self._sync_exercises(day_id=day.id, exercises=day.day_exercises)

    async def save(self, workout: Workout) -> Workout:
        if workout.id is None:
            raise WorkoutNotCreatedError()

        workout_db = self._get_from_db(workout.id)

        if workout_db is None:
            raise WorkoutConcurrencyError(id=workout.id)

        workout_db.name = workout.name
        workout_db.description = workout.description
        workout_db.public = workout.public
        self._sync_days(days=workout.training_days)
        workout_db.training_days = deepcopy(workout.training_days)

        return deepcopy(workout_db)

    async def delete(self, id: int) -> None:
        self._storage.pop(id)
