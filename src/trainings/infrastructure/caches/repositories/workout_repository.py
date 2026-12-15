from src.trainings.domain.models.workout import Workout
from src.trainings.infrastructure.caches.ports import IWorkoutCache
from src.trainings.infrastructure.ports import IWorkoutRepository


class CachedWorkoutRepository:
    def __init__(self, repo: IWorkoutRepository, cache: IWorkoutCache) -> None:
        self._repo = repo
        self._cache = cache

    async def get(self, id: int) -> Workout | None:
        return await self._repo.get(id=id)

    async def create(self, workout: Workout) -> Workout:
        return await self._repo.create(workout=workout)

    async def save(self, workout: Workout) -> Workout:
        workout = await self._repo.save(workout=workout)

        if workout.id is not None:
            await self._cache.delete(id=workout.id)

        return workout

    async def delete(self, id: int) -> None:
        await self._repo.delete(id=id)
        await self._cache.delete(id=id)
