
from src.trainings.application.dto.workout import WorkoutReadDTO
from src.trainings.application.ports.workout import IWorkoutReader
from src.trainings.domain.exceptions.workout_exceptions import (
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
