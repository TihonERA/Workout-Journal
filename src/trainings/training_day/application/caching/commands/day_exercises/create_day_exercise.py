from src.trainings.training_day.application.dto import CreateDayExerciseCommand
from src.trainings.training_day.application.ports import (
    ICreateDayExerciseUseCase,
    ITrainingDayCacheDeleter,
)
from src.trainings.training_day.domain.training_day_model import TrainingDay


class CachedCreateDayExerciseUseCase:
    def __init__(
        self,
        use_case: ICreateDayExerciseUseCase,
        training_day_cache: ITrainingDayCacheDeleter,
    ) -> None:
        self._use_case = use_case
        self._cache = training_day_cache

    async def __call__(self, command: CreateDayExerciseCommand) -> TrainingDay:
        day = await self._use_case(command=command)

        await self._cache.delete(id=command.day_id)

        return day
