from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_serializer

from src.shared.domain.value_objects.entity_title import EntityTitle


class WorkoutResponse(BaseModel):
    id: int
    user_id: UUID
    name: EntityTitle
    description: str | None
    public: bool

    @field_serializer("name")
    def serialize_name(self, name: EntityTitle) -> str:
        return name.value

    model_config = ConfigDict(from_attributes=True)


class WorkoutDetailResponse(WorkoutResponse):
    training_days: list


class CreateWorkout(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    description: str | None = None
    public: bool


class UpdateWorkout(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    description: str | None = None
    public: bool | None = None
