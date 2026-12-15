from uuid import UUID, uuid4

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.trainings.domain.models.day_exercise import DayExercise
from src.trainings.domain.models.training_day import TrainingDay
from src.trainings.domain.models.workout import Workout
from src.trainings.domain.value_objects.day_order import DayOrder
from src.trainings.domain.value_objects.exercise_order import ExerciseOrder


def make_workout(
    id: int | None = None,
    user_id: UUID | None = None,
    name: str = "name",
    description: str | None = None,
    public: bool = False,
    training_days: list[TrainingDay] | None = None,
) -> Workout:
    days = training_days or []

    if id is not None:
        for day in days:
            day.workout_id = id

    return Workout(
        id=id,
        user_id=user_id or uuid4(),
        name=EntityTitle(value=name),
        description=description,
        public=public,
        training_days=training_days or [],
    )


def make_training_day(
    id: int | None = 1,
    workout_id: int = 1,
    name: str = "name",
    day_order: int = 1,
    day_exercises: list[DayExercise] | None = None,
) -> TrainingDay:
    return TrainingDay(
        id=id,
        workout_id=workout_id,
        name=EntityTitle(value=name),
        day_order=DayOrder(value=day_order),
        day_exercises=day_exercises or [],
    )


def make_day_exercise(
    day_id: int = 1, exercise_id: int = 1, exercise_order: int = 1
) -> DayExercise:
    return DayExercise(
        day_id=day_id,
        exercise_id=exercise_id,
        exercise_order=ExerciseOrder(value=exercise_order),
    )
