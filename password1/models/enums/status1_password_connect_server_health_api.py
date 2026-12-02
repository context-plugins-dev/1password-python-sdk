from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status1PasswordConnectServerHealthApi(str, Enum):
    """The status of the dependency."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    ERROR = "ERROR"

    __str__ = str.__str__


Status1PasswordConnectServerHealthApiOrStr: TypeAlias = Annotated[
    Status1PasswordConnectServerHealthApi | str, open_enum_validator(Status1PasswordConnectServerHealthApi)
]
