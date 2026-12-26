from uuid import UUID

from src.shared.domain.value_objects.entity_title import EntityTitle

DEFAULT_NAME_TEXT = "name"
DEFAULT_TITLE = EntityTitle(value=DEFAULT_NAME_TEXT)
DEFAULT_USER_ID = UUID("00000000-0000-0000-0000-000000000002")
