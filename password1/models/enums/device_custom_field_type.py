from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeviceCustomFieldType(str, Enum):
    NUMBER = "Number"
    TEXT = "Text"
    OPTION = "Option"
    DATE = "Date"
    LINK = "Link"
    EMAIL = "Email"
    CURRENCY = "Currency"

    __str__ = str.__str__


DeviceCustomFieldTypeOrStr: TypeAlias = Annotated[
    DeviceCustomFieldType | str, open_enum_validator(DeviceCustomFieldType)
]
