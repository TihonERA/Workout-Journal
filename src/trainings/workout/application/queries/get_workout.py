from src.trainings.workout.application.dto import WorkoutReadDTO
from src.trainings.workout.application.ports import IWorkoutReader
from src.trainings.workout.domain.exceptions.workout_exceptions import (
    WorkoutNotFound,
)


class GetWorkoutUseCase:
    def __init__(self, workout_reader: IWorkoutReader) -> None:
        self._workout_reader = workout_reader

    async def __call__(self, workout_id: int) -> WorkoutReadDTO:
        workout = await self._workout_reader.get(workout_id)

        if workout is None:
            raise WorkoutNotFound(workout_id)

        return workout
