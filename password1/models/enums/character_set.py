from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CharacterSet(str, Enum):
    LETTERS = "LETTERS"
    DIGITS = "DIGITS"
    SYMBOLS = "SYMBOLS"

    __str__ = str.__str__


CharacterSetOrStr: TypeAlias = Annotated[CharacterSet | str, open_enum_validator(CharacterSet)]
