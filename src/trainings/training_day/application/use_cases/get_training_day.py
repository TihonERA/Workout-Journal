from typing import Protocol

from src.trainings.training_day.application.dto import TrainingDayReadDTO
from src.trainings.training_day.domain.exceptions.training_day_exceptions import (
    TrainingDayNotFound,
)


class TrainingDayReaderPort(Protocol):
    async def get(self, id: int) -> TrainingDayReadDTO | None: ...


class GetTrainingDayUseCase:
    def __init__(
        self,
        tr_day_reader: TrainingDayReaderPort,
    ) -> None:
        self._tr_day_reader = tr_day_reader

    async def __call__(self, day_id: int) -> TrainingDayReadDTO:
        training_day = await self._tr_day_reader.get(id=day_id)

        if training_day is None:
            raise TrainingDayNotFound

        return training_day
