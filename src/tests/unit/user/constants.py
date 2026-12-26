from src.shared.domain.value_objects.entity_title import EntityTitle
from src.user.domain.value_objects.email import Email
from src.user.domain.value_objects.login import Login

DEFAULT_LOGIN_TEXT = "login"
DEFAULT_EMAIL_TEXT = "email@gmail.com"
DEFUAULT_LOGIN = Login(DEFAULT_LOGIN_TEXT)
DEFAULT_EMAIL = Email(DEFAULT_EMAIL_TEXT)
DEFAULT_PASSWORD = "password"
DEFAULT_HASHED_PASSWORD = "hash_password"

DEFAULT_NEW_NAME_TEXT = "new_name"
DEFAULT_NEW_NAME = EntityTitle(DEFAULT_NEW_NAME_TEXT)
DEFAULT_NEW_LOGIN_TEXT = "new_login"
DEFAULT_NEW_LOGIN = Login(DEFAULT_NEW_LOGIN_TEXT)
DEFAULT_NEW_EMAIL_TEXT = "new_email@gmail.com"
DEFAULT_NEW_EMAIL = Email(DEFAULT_NEW_EMAIL_TEXT)
DEFAULT_NEW_HASHED_PASSWORD = "new_hashed_password"
