from typing import Protocol

from src.trainings.training_day.application.dto import TrainingDayReadDTO
from src.trainings.training_day.application.ports import IGetTrainingDayUseCase


class ITrainingDayCache(Protocol):
    async def get(self, id: int) -> TrainingDayReadDTO | None: ...
    async def set(self, training_day: TrainingDayReadDTO) -> None: ...


class CachedGetTrainingDayUseCase:
    def __init__(
        self, use_case: IGetTrainingDayUseCase, cache: ITrainingDayCache
    ) -> None:
        self._use_case = use_case
        self._cache = cache

    async def __call__(self, day_id: int) -> TrainingDayReadDTO:
        if day := await self._cache.get(id=day_id):
            return day

        day = await self._use_case(day_id=day_id)

        await self._cache.set(training_day=day)

        return day
