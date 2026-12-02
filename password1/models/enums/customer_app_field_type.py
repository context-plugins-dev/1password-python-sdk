from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CustomerAppFieldType(str, Enum):
    NUMBER = "Number"
    TEXT = "Text"
    OPTION = "Option"
    DATE = "Date"
    LINK = "Link"
    PERSON = "Person"
    EMAIL = "Email"
    CURRENCY = "Currency"

    __str__ = str.__str__


CustomerAppFieldTypeOrStr: TypeAlias = Annotated[CustomerAppFieldType | str, open_enum_validator(CustomerAppFieldType)]
