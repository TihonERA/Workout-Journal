from typing import Protocol

from src.trainings.application.dto.training_day import TrainingDayReadDTO
from src.trainings.domain.exceptions.training_day_exceptions import (
    TrainingDayAccessDenied,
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

    async def __call__(self, workout_id: int, day_id: int) -> TrainingDayReadDTO:
        training_day = await self._tr_day_reader.get(day_id)

        if training_day is None:
            raise TrainingDayNotFound

        if training_day.workout_id != workout_id:
            raise TrainingDayAccessDenied()

        return training_day
