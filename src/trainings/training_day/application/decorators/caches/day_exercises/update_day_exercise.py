from src.trainings.training_day.application.dto import UpdateDayExerciseCommand
from src.trainings.training_day.application.ports import (
    ITrainingDayCacheDeleter,
    IUpdateDayExerciseUseCase,
)
from src.trainings.training_day.domain.training_day_model import TrainingDay


class CachedUpdateDayExerciseUseCase:
    def __init__(
        self,
        use_case: IUpdateDayExerciseUseCase,
        training_day_cache: ITrainingDayCacheDeleter,
    ) -> None:
        self._use_case = use_case
        self._cache = training_day_cache

    async def __call__(self, command: UpdateDayExerciseCommand) -> TrainingDay:
        day = await self._use_case(command=command)

        await self._cache.delete(id=command.day_id)

        return day
