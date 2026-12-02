from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PersonType(str, Enum):
    EMPLOYEE = "Employee"
    CONTRACTOR = "Contractor"
    SERVICE_ACCOUNT = "ServiceAccount"
    EXTERNAL = "External"

    __str__ = str.__str__


PersonTypeOrStr: TypeAlias = Annotated[PersonType | str, open_enum_validator(PersonType)]
