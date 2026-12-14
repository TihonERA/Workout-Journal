from uuid import uuid4

import pytest

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.tests.unit.trainings.domain.helpers import make_workout


def test_update_success() -> None:
    user_id = uuid4()
    workout = make_workout(user_id=user_id)
    new_name = EntityTitle("new_workout")
    new_description = "new_description"
    new_public = True

    workout.update(name=new_name, description=new_description, public=new_public)

    assert workout.id is None
    assert workout.user_id == user_id
    assert workout.name == new_name
    assert workout.description == new_description
    assert workout.public == new_public


INITIAL_NAME = EntityTitle(value="initial name")
INITIAL_DESCRIPTION = "initial description"
INITIAL_PUBLIC = False

NEW_NAME = EntityTitle(value="new name")
NEW_DESCRIPTION = "new description"
NEW_PUBLIC = True


@pytest.mark.parametrize(
    "update_kwargs, expected_values",
    [
        pytest.param(
            {"name": NEW_NAME},
            {
                "name": NEW_NAME,
                "description": INITIAL_DESCRIPTION,
                "public": INITIAL_PUBLIC,
            },
            id="partial_name",
        ),
        pytest.param(
            {"description": NEW_DESCRIPTION},
            {
                "name": INITIAL_NAME,
                "description": NEW_DESCRIPTION,
                "public": INITIAL_PUBLIC,
            },
            id="partial_description",
        ),
        pytest.param(
            {"public": NEW_PUBLIC},
            {
                "name": INITIAL_NAME,
                "description": INITIAL_DESCRIPTION,
                "public": NEW_PUBLIC,
            },
        ),
    ],
)
def test_update_partial(update_kwargs: dict, expected_values: dict) -> None:
    user_id = uuid4()
    workout = make_workout(
        user_id=user_id,
        name=INITIAL_NAME.value,
        description=INITIAL_DESCRIPTION,
        public=INITIAL_PUBLIC,
    )

    workout.update(**update_kwargs)

    assert workout.id is None
    assert workout.user_id == user_id
    assert workout.name == expected_values["name"]
    assert workout.description == expected_values["description"]
    assert workout.public == expected_values["public"]
