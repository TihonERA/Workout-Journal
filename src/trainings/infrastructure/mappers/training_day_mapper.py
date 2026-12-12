from src.shared.domain.value_objects.entity_title import EntityTitle
from src.trainings.application.dto.training_day import (
    TrainingDayReadDTO,
)
from src.trainings.domain.models.training_day import TrainingDay
from src.trainings.domain.value_objects.day_order import DayOrder
from src.trainings.infrastructure.mappers.day_exercisse_mapper import DayExerciseMapper
from src.trainings.infrastructure.models.trainingday import (
    TrainingDayModel,
)


class TrainingDayMapper:
    @staticmethod
    def to_orm(training_day: TrainingDay) -> TrainingDayModel:
        return TrainingDayModel(
            workout_id=training_day.workout_id,
            name=training_day.name.value,
            day_order=training_day.day_order.value,
        )

    @classmethod
    def to_domain(cls, training_day_model: TrainingDayModel) -> TrainingDay:
        return TrainingDay(
            id=training_day_model.id,
            workout_id=training_day_model.workout_id,
            name=EntityTitle(training_day_model.name),
            day_order=DayOrder(training_day_model.day_order),
            day_exercises=[
                DayExerciseMapper.to_domain(day_exercise=d)
                for d in training_day_model.day_exercises
            ],
        )

    @classmethod
    def to_dto(cls, training_day: TrainingDayModel) -> TrainingDayReadDTO:
        return TrainingDayReadDTO(
            id=training_day.id,
            workout_id=training_day.workout_id,
            name=training_day.name,
            day_order=training_day.day_order,
            day_exercises=[
                DayExerciseMapper.to_dto(d) for d in training_day.day_exercises
            ],
        )
