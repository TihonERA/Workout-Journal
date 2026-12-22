from src.shared.domain.value_objects.entity_title import EntityTitle
from src.training_records.application.dto import (
    PeriodRead,
    TrainingRecordRead,
    WorkoutReferenceRead,
)
from src.training_records.domain.models.training_record import TrainingRecord
from src.training_records.domain.value_objects.time_period import TimePeriod
from src.training_records.domain.value_objects.time_stamp import TimeStamp
from src.training_records.domain.value_objects.workout_reference import WorkoutReference
from src.training_records.infrastructure.mappers.exercise_record_mapper import (
    ExerciseRecordMapper,
)
from src.training_records.infrastructure.models.training_record import (
    TrainingRecordModel,
)


class TrainingRecordMapper:
    @staticmethod
    def to_orm(training_record: TrainingRecord) -> TrainingRecordModel:
        return TrainingRecordModel(
            id=training_record.id,
            user_id=training_record.user_id,
            workout_id=(
                training_record.workout_reference.workout_id
                if training_record.workout_reference is not None
                else None
            ),
            day_id=(
                training_record.workout_reference.day_id
                if training_record.workout_reference is not None
                else None
            ),
            name=training_record.name.value,
            started_at=training_record.period.started_at.value,
            finished_at=training_record.period.finished_at.value,
            exercise_records=[
                ExerciseRecordMapper.to_orm(e) for e in training_record.exercise_records
            ],
        )

    @staticmethod
    def to_domain(training_record_model: TrainingRecordModel) -> TrainingRecord:
        return TrainingRecord(
            id=training_record_model.id,
            user_id=training_record_model.user_id,
            workout_reference=(
                WorkoutReference(
                    workout_id=training_record_model.workout_id,
                    day_id=training_record_model.day_id,
                )
                if training_record_model.workout_id is not None
                and training_record_model.day_id is not None
                else None
            ),
            name=EntityTitle(value=training_record_model.name),
            period=TimePeriod(
                started_at=TimeStamp(value=training_record_model.started_at),
                finished_at=TimeStamp(value=training_record_model.finished_at),
            ),
            exercise_records=[
                ExerciseRecordMapper.to_domain(exercise_record_model=e)
                for e in training_record_model.exercise_records
            ],
        )

    @staticmethod
    def to_read(training_record_model: TrainingRecordModel) -> TrainingRecordRead:
        return TrainingRecordRead(
            id=training_record_model.id,
            user_id=training_record_model.user_id,
            workout_reference=(
                WorkoutReferenceRead(
                    workout_id=training_record_model.workout_id,
                    day_id=training_record_model.day_id,
                )
                if training_record_model.workout_id is not None
                and training_record_model.day_id is not None
                else None
            ),
            name=training_record_model.name,
            period=PeriodRead(
                started_at=training_record_model.started_at,
                finished_at=training_record_model.finished_at,
            ),
            exercise_records=[
                ExerciseRecordMapper.to_read(e)
                for e in training_record_model.exercise_records
            ],
        )
