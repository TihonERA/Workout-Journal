from src.shared.domain.value_objects.entity_title import EntityTitle
from src.trainings.application.dto.workout import WorkoutReadDTO
from src.trainings.domain.models.workout import Workout
from src.trainings.infrastructure.mappers.training_day_mapper import TrainingDayMapper
from src.trainings.infrastructure.models.workout import WorkoutModel


class WorkoutMapper:
    @staticmethod
    def to_domain(workout_model: WorkoutModel) -> Workout:
        return Workout(
            id=workout_model.id,
            user_id=workout_model.user_id,
            name=EntityTitle(workout_model.name),
            description=workout_model.description,
            public=workout_model.public,
            training_days=[
                TrainingDayMapper.to_domain(d) for d in workout_model.training_days
            ],
        )

    @staticmethod
    def to_orm(workout: Workout) -> WorkoutModel:
        return WorkoutModel(
            user_id=workout.user_id,
            name=workout.name.value,
            description=workout.description,
            public=workout.public,
        )

    @classmethod
    def to_dto(cls, workout: WorkoutModel) -> WorkoutReadDTO:
        return WorkoutReadDTO(
            id=workout.id,
            user_id=workout.user_id,
            name=workout.name,
            description=workout.description,
            public=workout.public,
            training_days=[TrainingDayMapper.to_dto(d) for d in workout.training_days],
        )
