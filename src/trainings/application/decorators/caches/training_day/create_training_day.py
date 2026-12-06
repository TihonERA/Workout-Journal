from src.trainings.application.dto.training_day import CreateTrainingDayCommand
from src.trainings.application.ports.training_day import ICreateTrainingDayUseCase
from src.trainings.application.ports.workout import IWorkoutCacheDeleter
from src.trainings.domain.training_day_model import TrainingDay


class CachedCreateTrainingDayUseCase:
    def __init__(
        self, use_case: ICreateTrainingDayUseCase, workout_cache: IWorkoutCacheDeleter
    ) -> None:
        self._use_case = use_case
        self._workout_cache = workout_cache

    async def __call__(self, command: CreateTrainingDayCommand) -> TrainingDay:
        training_day = await self._use_case(command=command)

        await self._workout_cache.delete(id=command.workout_id)

        return training_day
