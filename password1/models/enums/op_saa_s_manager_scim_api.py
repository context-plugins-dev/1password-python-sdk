from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OpSaaSManagerScimApi(str, Enum):
    """The patch operation."""

    ADD = "add"
    REMOVE = "remove"
    REPLACE = "replace"

    __str__ = str.__str__


OpSaaSManagerScimApiOrStr: TypeAlias = Annotated[OpSaaSManagerScimApi | str, open_enum_validator(OpSaaSManagerScimApi)]
