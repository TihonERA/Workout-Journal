from src.trainings.application.dto.training_day import DayExerciseReadDTO
from src.trainings.domain.models.day_exercise import DayExercise
from src.trainings.domain.value_objects.exercise_order import ExerciseOrder
from src.trainings.infrastructure.models.dayexercise import DayExerciseModel


class DayExerciseMapper:
    @staticmethod
    def to_orm(day_exercise: DayExercise) -> DayExerciseModel:
        return DayExerciseModel(
            day_id=day_exercise.day_id,
            exercise_id=day_exercise.exercise_id,
            exercise_order=day_exercise.exercise_order.value,
        )

    @staticmethod
    def to_domain(day_exercise: DayExerciseModel) -> DayExercise:
        return DayExercise(
            day_id=day_exercise.day_id,
            exercise_id=day_exercise.exercise_id,
            exercise_order=ExerciseOrder(day_exercise.exercise_order),
        )

    @staticmethod
    def to_dto(day_exercise: DayExerciseModel) -> DayExerciseReadDTO:
        return DayExerciseReadDTO(
            day_id=day_exercise.day_id,
            exercise_id=day_exercise.exercise_id,
            exercise_order=day_exercise.exercise_order,
        )
