from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type1PasswordConnectServerVaultsApi(str, Enum):
    """The type of the vault."""

    USER_CREATED = "USER_CREATED"
    PERSONAL = "PERSONAL"
    EVERYONE = "EVERYONE"
    TRANSFER = "TRANSFER"

    __str__ = str.__str__


Type1PasswordConnectServerVaultsApiOrStr: TypeAlias = Annotated[
    Type1PasswordConnectServerVaultsApi | str, open_enum_validator(Type1PasswordConnectServerVaultsApi)
]
