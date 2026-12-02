from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusType(str, Enum):
    """The base status the device's status maps to. Custom statuses always map to one of these."""

    NEW = "New"
    READY_TO_DEPLOY = "ReadyToDeploy"
    DEPLOYED = "Deployed"
    OUT_FOR_REPAIR = "OutForRepair"
    RETIRED = "Retired"

    __str__ = str.__str__


StatusTypeOrStr: TypeAlias = Annotated[StatusType | str, open_enum_validator(StatusType)]
