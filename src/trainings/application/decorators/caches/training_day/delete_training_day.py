from typing import Protocol

from src.trainings.application.ports.training_day import (
    IDeleteTrainingDayUseCase,
)
from src.trainings.application.ports.workout import IWorkoutCacheDeleter


class ITrainingDayCacheDeleter(Protocol):
    async def delete(self, id: int) -> None: ...


class CachedDeleteTrainingDay:
    def __init__(
        self,
        use_case: IDeleteTrainingDayUseCase,
        workout_cache: IWorkoutCacheDeleter,
        training_day_cache: ITrainingDayCacheDeleter,
    ) -> None:
        self._use_case = use_case
        self._workout_cache = workout_cache
        self._training_day_cache = training_day_cache

    async def __call__(self, workout_id: int, day_id: int) -> None:
        await self._use_case(workout_id=workout_id, day_id=day_id)

        await self._workout_cache.delete(id=workout_id)
        await self._training_day_cache.delete(id=day_id)
