from pydantic import TypeAdapter

from src.training_records.application.dto import TrainingRecordRead


class TrainingRecordCacheSerializer:
    _TRAINING_RECORD_ADAPTER = TypeAdapter(TrainingRecordRead)
    _TRAINING_RECORDS_LIST_ADAPTER = TypeAdapter(list[TrainingRecordRead])

    @classmethod
    def to_json_training_record(cls, training_record: TrainingRecordRead) -> str:
        return cls._TRAINING_RECORD_ADAPTER.dump_json(training_record).decode()

    @classmethod
    def to_json_training_records(
        cls, training_records: list[TrainingRecordRead]
    ) -> str:
        return cls._TRAINING_RECORDS_LIST_ADAPTER.dump_json(training_records).decode()

    @classmethod
    def to_training_record(
        cls, training_record_json: str | bytes
    ) -> TrainingRecordRead:
        return cls._TRAINING_RECORD_ADAPTER.validate_json(training_record_json)

    @classmethod
    def to_training_records(
        cls, training_records_json: str | bytes
    ) -> list[TrainingRecordRead]:
        return cls._TRAINING_RECORDS_LIST_ADAPTER.validate_json(training_records_json)
