from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAppAccount(str, Enum):
    """The account's status on the application"""

    ACTIVE = "Active"
    INACTIVE = "Inactive"
    NOT_PROVISIONED = "NotProvisioned"
    SUSPENDED = "Suspended"
    DELETED = "Deleted"
    UNKNOWN = "Unknown"
    WAITING_TO_PROVISION = "WaitingToProvision"

    __str__ = str.__str__


StatusAppAccountOrStr: TypeAlias = Annotated[StatusAppAccount | str, open_enum_validator(StatusAppAccount)]
