from uuid import UUID

from src.trainings.application.dto.workout import WorkoutReadDTO
from src.trainings.application.ports.workout import IWorkoutReader
from src.trainings.infrastructure.caches.ports import IWorkoutCache


class CachedWorkoutReader:
    def __init__(self, reader: IWorkoutReader, cache: IWorkoutCache) -> None:
        self._reader = reader
        self._cache = cache

    async def get(self, user_id: UUID, id: int) -> WorkoutReadDTO | None:
        if workout := await self._cache.get(id=id):
            return workout

        workout = await self._reader.get(user_id=user_id, id=id)

        if workout is not None:
            await self._cache.set(workout=workout)

        return workout
