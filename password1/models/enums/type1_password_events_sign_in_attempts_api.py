from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type1PasswordEventsSignInAttemptsApi(str, Enum):
    """The type of sign-in method used."""

    CREDENTIALS_OK = "credentials_ok"
    MFA_OK = "mfa_ok"
    PASSWORD_SECRET_BAD = "password_secret_bad"
    MFA_MISSING = "mfa_missing"
    TOTP_DISABLED = "totp_disabled"
    TOTP_BAD = "totp_bad"
    U2F_FAILED = "u2f_failed"
    DUO_FAILED = "duo_failed"
    DUO_NATIVE_FAILED = "duo_native_failed"
    SSO_FAILED = "sso_failed"

    __str__ = str.__str__


Type1PasswordEventsSignInAttemptsApiOrStr: TypeAlias = Annotated[
    Type1PasswordEventsSignInAttemptsApi | str, open_enum_validator(Type1PasswordEventsSignInAttemptsApi)
]
