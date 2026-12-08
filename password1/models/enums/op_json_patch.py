from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OpJsonPatch(str, Enum):
    """The operation to perform."""

    ADD = "add"
    REMOVE = "remove"
    REPLACE = "replace"

    __str__ = str.__str__


OpJsonPatchOrStr: TypeAlias = Annotated[OpJsonPatch | str, open_enum_validator(OpJsonPatch)]
