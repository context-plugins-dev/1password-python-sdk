from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PersonStatus(str, Enum):
    NEW = "New"
    TERMINATED = "Terminated"
    ACTIVE = "Active"
    UNKNOWN = "Unknown"

    __str__ = str.__str__


PersonStatusOrStr: TypeAlias = Annotated[PersonStatus | str, open_enum_validator(PersonStatus)]
