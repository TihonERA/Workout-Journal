from src.training_records.application.dto import SetRecordRead
from src.training_records.domain.models.set_record import SetRecord
from src.training_records.domain.value_objects.reps import Reps
from src.training_records.domain.value_objects.set_number import SetNumber
from src.training_records.domain.value_objects.time_for_set_in_seconds import (
    TimeForSetInSeconds,
)
from src.training_records.domain.value_objects.weight import Weight
from src.training_records.infrastructure.models.set_record import SetRecordModel


class SetRecordMapper:
    @staticmethod
    def to_orm(set_record: SetRecord) -> SetRecordModel:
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
    def to_domain(set_record_model: SetRecordModel) -> SetRecord:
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
    def to_read(set_record_model: SetRecordModel) -> SetRecordRead:
        return SetRecordRead(
            set_number=set_record_model.set_number,
            reps=set_record_model.reps,
            weight=set_record_model.weight,
            time_for_set_in_seconds=set_record_model.time_for_set_in_seconds,
        )
