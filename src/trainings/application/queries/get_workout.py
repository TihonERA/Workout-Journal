from uuid import UUID

from src.trainings.application.dto.workout import WorkoutReadDTO
from src.trainings.application.exceptions.workout import WorkoutNotFoundError
from src.trainings.application.ports.workout import IWorkoutReader


class GetWorkoutUseCase:
    def __init__(self, workout_reader: IWorkoutReader) -> None:
        self._workout_reader = workout_reader

    async def __call__(self, user_id: UUID, workout_id: int) -> WorkoutReadDTO:
        workout = await self._workout_reader.get(user_id=user_id, id=workout_id)

        if workout is None:
            raise WorkoutNotFoundError(workout_id)

        return workout
