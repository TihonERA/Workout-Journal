from src.trainings.training_day.application.dto import TrainingDayReadDTO
from src.trainings.training_day.application.ports import (
    ITrainingDayCache,
    ITrainingDayReader,
)


class CachedTrainingDayReader:
    def __init__(self, reader: ITrainingDayReader, cache: ITrainingDayCache) -> None:
        self._reader = reader
        self._cache = cache

    async def get(self, id: int) -> TrainingDayReadDTO | None:
        if day := await self._cache.get(id=id):
            return day

        day = await self._reader.get(id=id)

        if day is not None:
            await self._cache.set(training_day=day)

        return day
