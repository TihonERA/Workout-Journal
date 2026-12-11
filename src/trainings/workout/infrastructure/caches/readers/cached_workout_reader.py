from src.trainings.workout.application.dto import WorkoutReadDTO
from src.trainings.workout.application.ports import IWorkoutCache, IWorkoutReader


class CachedWorkoutReader:
    def __init__(self, reader: IWorkoutReader, cache: IWorkoutCache) -> None:
        self._reader = reader
        self._cache = cache

    async def get(self, id: int) -> WorkoutReadDTO | None:
        if workout := await self._cache.get(id=id):
            return workout

        workout = await self._reader.get(id=id)

        if workout is not None:
            await self._cache.set(workout=workout)

        return workout
