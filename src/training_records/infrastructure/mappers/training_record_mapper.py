from src.shared.domain.value_objects.entity_title import EntityTitle
from src.shared.domain.value_objects.exercise_order import ExerciseOrder
from src.training_records.domain.models.exercise_record import ExerciseRecord
from src.training_records.domain.models.set_record import SetRecord
from src.training_records.domain.models.training_record import TrainingRecord
from src.training_records.domain.value_objects.reps import Reps
from src.training_records.domain.value_objects.set_number import SetNumber
from src.training_records.domain.value_objects.time_for_set_in_seconds import (
    TimeForSetInSeconds,
)
from src.training_records.domain.value_objects.time_period import TimePeriod
from src.training_records.domain.value_objects.time_stamp import TimeStamp
from src.training_records.domain.value_objects.weight import Weight
from src.training_records.domain.value_objects.workout_reference import WorkoutReference
from src.training_records.infrastructure.models.exercise_record import (
    ExerciseRecordModel,
)
from src.training_records.infrastructure.models.set_record import SetRecordModel
from src.training_records.infrastructure.models.training_record import (
    TrainingRecordModel,
)


class TrainingRecordMapper:
    @staticmethod
    def _to_orm_set_record(set_record: SetRecord) -> SetRecordModel:
        return SetRecordModel(
            set_number=set_record.set_number.value,
            reps=set_record.reps.value if set_record.reps is not None else None,
            weight=set_record.weight.value if set_record.weight is not None else None,
            time_for_set_in_seconds=(
                set_record.time_for_set_in_seconds.value
                if set_record.time_for_set_in_seconds is not None
                else None
            ),
        )

    @staticmethod
    def _to_orm_exercise_record(exercise_record: ExerciseRecord) -> ExerciseRecordModel:
        return ExerciseRecordModel(
            exercise_id=exercise_record.exercise_id,
            exercise_order=exercise_record.exercise_order.value,
            set_records=[
                TrainingRecordMapper._to_orm_set_record(s) for s in exercise_record.sets
            ],
        )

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
                TrainingRecordMapper._to_orm_exercise_record(e)
                for e in training_record.exercise_records
            ],
        )

    @staticmethod
    def to_domain_set_record(set_record_model: SetRecordModel) -> SetRecord:
        return SetRecord(
            set_number=SetNumber(value=set_record_model.set_number),
            reps=(
                Reps(value=set_record_model.reps)
                if set_record_model.reps is not None
                else None
            ),
            weight=(
                Weight(value=set_record_model.weight)
                if set_record_model.weight is not None
                else None
            ),
            time_for_set_in_seconds=(
                TimeForSetInSeconds(value=((set_record_model.time_for_set_in_seconds)))
                if set_record_model.time_for_set_in_seconds is not None
                else None
            ),
        )

    @staticmethod
    def to_domain_exercise_record(
        exercise_record_model: ExerciseRecordModel,
    ) -> ExerciseRecord:
        return ExerciseRecord(
            exercise_id=exercise_record_model.exercise_id,
            exercise_order=ExerciseOrder(value=exercise_record_model.exercise_order),
            sets=[
                TrainingRecordMapper.to_domain_set_record(s)
                for s in exercise_record_model.set_records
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
                TrainingRecordMapper.to_domain_exercise_record(exercise_record_model=e)
                for e in training_record_model.exercise_records
            ],
        )
