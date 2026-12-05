from src.trainings.application.dto.training_day import UpdateTrainingDayCommand
from src.trainings.application.ports.training_day import (
    ITrainingDayCache,
    IUpdateTrainingDayUseCase,
)
from src.trainings.application.ports.workout import IWorkoutCache
from src.trainings.domain.training_day_model import TrainingDay


class CachedUpdateTrainingDayUseCase:
    def __init__(
        self,
        use_case: IUpdateTrainingDayUseCase,
        workout_cache: IWorkoutCache,
        training_day_cache: ITrainingDayCache,
    ) -> None:
        self._use_case = use_case
        self._workout_cache = workout_cache
        self._training_day_cache = training_day_cache

    async def __call__(self, command: UpdateTrainingDayCommand) -> TrainingDay:
        day = await self._use_case(command=command)

        await self._workout_cache.delete(id=command.workout_id)
        await self._training_day_cache.delete(id=command.day_id)

        return day
