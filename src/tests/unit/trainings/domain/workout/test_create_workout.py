from uuid import uuid4

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.trainings.domain.models.workout import Workout


def test_success() -> None:
    user_id = uuid4()
    name = EntityTitle(value="workout")
    description = "description"
    public = True
    workout = Workout.create(
        user_id=user_id,
        name=name,
        description=description,
        public=public,
    )

    assert workout.id is None
    assert workout.user_id == user_id
    assert workout.name == name
    assert workout.description == description
    assert workout.public == public
