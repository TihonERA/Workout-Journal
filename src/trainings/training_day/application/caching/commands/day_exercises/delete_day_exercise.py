from src.trainings.training_day.application.ports import (
    IDeleteDayExerciseUseCase,
    ITrainingDayCacheDeleter,
)
from src.trainings.training_day.domain.training_day_model import TrainingDay


class CachedDeleteDayExerciseUseCase:
    def __init__(
        self,
        use_case: IDeleteDayExerciseUseCase,
        training_day_cache: ITrainingDayCacheDeleter,
    ) -> None:
        self._use_case = use_case
        self._cache = training_day_cache

    async def __call__(
        self, workout_id: int, day_id: int, exercise_id: int
    ) -> TrainingDay:
        day = await self._use_case(
            workout_id=workout_id, day_id=day_id, exercise_id=exercise_id
        )

        await self._cache.delete(id=day_id)

        return day
