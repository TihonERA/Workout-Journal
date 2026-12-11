from src.trainings.training_day.application.dto import (
    DayExerciseReadDTO,
    TrainingDayReadDTO,
)
from src.trainings.training_day.application.ports import ITrainingDayCache
from src.trainings.training_day.domain.day_exercise_model import DayExercise
from src.trainings.training_day.domain.training_day_model import TrainingDay


class TrainingDayCacheFactory:
    UNBOUNDED_TRAINING_DAY_ID = -1

    def __init__(self, training_day_cache: ITrainingDayCache) -> None:
        self._cache = training_day_cache

    def _make_day_exercise_dto(self, day_exercise: DayExercise) -> DayExerciseReadDTO:
        return DayExerciseReadDTO(
            day_id=day_exercise.day_id or self.UNBOUNDED_TRAINING_DAY_ID,
            exercise_id=day_exercise.exercise_id,
            exercise_order=day_exercise.exercise_order.value,
        )

    async def seed_training_day(self, training_day: TrainingDay) -> None:
        training_day_dto = TrainingDayReadDTO(
            id=training_day.id or self.UNBOUNDED_TRAINING_DAY_ID,
            workout_id=training_day.workout_id,
            name=training_day.name.value,
            day_order=training_day.day_order.value,
            day_exercises=[
                self._make_day_exercise_dto(d) for d in training_day.day_exercises
            ],
        )

        await self._cache.set(training_day_dto)
