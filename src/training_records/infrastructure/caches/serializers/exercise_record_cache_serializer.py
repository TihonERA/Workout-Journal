from pydantic import TypeAdapter

from src.training_records.application.dto import ExerciseRecordRead


class ExerciseRecordCacheSerializer:
    _EXERCISE_RECORDS_ADAPTER = TypeAdapter(list[ExerciseRecordRead])

    @classmethod
    def to_json(cls, exercise_records: list[ExerciseRecordRead]) -> str:
        return cls._EXERCISE_RECORDS_ADAPTER.dump_json(exercise_records).decode()

    @classmethod
    def to_exercise_records(
        cls, exercise_records_json: str | bytes
    ) -> list[ExerciseRecordRead]:
        return cls._EXERCISE_RECORDS_ADAPTER.validate_json(exercise_records_json)
