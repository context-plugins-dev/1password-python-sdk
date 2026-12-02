from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Category1PasswordEventsSignInAttemptsApi(str, Enum):
    """The category of the sign-in attempt."""

    SUCCESS = "success"
    CREDENTIALS_FAILED = "credentials_failed"
    MFA_FAILED = "mfa_failed"
    MODERN_VERSION_REQUIRED = "modern_version_required"
    SSO_FAILED = "sso_failed"

    __str__ = str.__str__


Category1PasswordEventsSignInAttemptsApiOrStr: TypeAlias = Annotated[
    Category1PasswordEventsSignInAttemptsApi | str, open_enum_validator(Category1PasswordEventsSignInAttemptsApi)
]
