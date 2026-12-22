from src.shared.domain.value_objects.exercise_order import ExerciseOrder
from src.training_records.application.dto import ExerciseRecordRead
from src.training_records.domain.models.exercise_record import ExerciseRecord
from src.training_records.infrastructure.mappers.set_record_mapper import (
    SetRecordMapper,
)
from src.training_records.infrastructure.models.exercise_record import (
    ExerciseRecordModel,
)


class ExerciseRecordMapper:
    @staticmethod
    def to_orm(exercise_record: ExerciseRecord) -> ExerciseRecordModel:
        return ExerciseRecordModel(
            exercise_id=exercise_record.exercise_id,
            exercise_order=exercise_record.exercise_order.value,
            set_records=[SetRecordMapper.to_orm(s) for s in exercise_record.sets],
        )

    @staticmethod
    def to_domain(
        exercise_record_model: ExerciseRecordModel,
    ) -> ExerciseRecord:
        return ExerciseRecord(
            exercise_id=exercise_record_model.exercise_id,
            exercise_order=ExerciseOrder(value=exercise_record_model.exercise_order),
            sets=[
                SetRecordMapper.to_domain(s) for s in exercise_record_model.set_records
            ],
        )

    @staticmethod
    def to_read(exercise_record_model: ExerciseRecordModel) -> ExerciseRecordRead:
        return ExerciseRecordRead(
            exercise_id=exercise_record_model.exercise_id,
            exercise_order=exercise_record_model.exercise_order,
            sets=[
                SetRecordMapper.to_read(s) for s in exercise_record_model.set_records
            ],
        )
