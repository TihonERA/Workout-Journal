from copy import deepcopy
from typing import Final

from src.trainings.application.dto.training_day import TrainingDayReadDTO


class FakeTrainingDayCache:
    PREFIX: Final = "training_day:"

    def __init__(self) -> None:
        self._cache: dict[str, TrainingDayReadDTO] = {}

    def _generate_key(self, id: int) -> str:
        return f"{self.PREFIX}{id}"

    async def get(self, id: int) -> TrainingDayReadDTO | None:
        return deepcopy(self._cache.get(self._generate_key(id)))

    async def set(self, training_day: TrainingDayReadDTO) -> None:
        self._cache[self._generate_key(training_day.id)] = deepcopy(training_day)

    async def delete(self, id: int) -> None:
        self._cache.pop(self._generate_key(id))
