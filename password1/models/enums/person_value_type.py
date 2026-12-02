from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PersonValueType(str, Enum):
    CONTACT = "Contact"
    USER = "User"

    __str__ = str.__str__


PersonValueTypeOrStr: TypeAlias = Annotated[PersonValueType | str, open_enum_validator(PersonValueType)]
