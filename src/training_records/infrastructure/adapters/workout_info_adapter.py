from uuid import UUID

from src.training_records.application.dto import WorkoutExerciseInfo, WorkoutInfo
from src.training_records.application.exceptions import (
    WorkoutDayInfoNotFoundError,
    WorkoutInfoNotFoundError,
)
from src.trainings.application.exceptions.workout import WorkoutNotFoundError
from src.trainings.application.ports.use_cases.workout import IGetWorkout


class WorkoutInfoAdapter:
    def __init__(self, get_workout: IGetWorkout) -> None:
        self._get_workout = get_workout

    async def get_workout_info(
        self, user_id: UUID, workout_id: int, day_id: int
    ) -> WorkoutInfo:
        try:
            workout = await self._get_workout(user_id=user_id, workout_id=workout_id)
        except WorkoutNotFoundError as err:
            raise WorkoutInfoNotFoundError(workout_id=workout_id) from err

        day = next((d for d in workout.training_days if d.id == day_id), None)

        if day is None:
            raise WorkoutDayInfoNotFoundError(workout_id=workout_id, day_id=day_id)

        exercises = [
            WorkoutExerciseInfo(
                exercise_id=e.exercise_id, exercise_order=e.exercise_order
            )
            for e in day.day_exercises
        ]

        return WorkoutInfo(name=workout.name, exercises=exercises)
