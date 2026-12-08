from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSaaSManagerApplicationsApi(str, Enum):
    """The account's status on the application"""

    ACTIVE = "Active"
    INACTIVE = "Inactive"
    NOT_PROVISIONED = "NotProvisioned"
    SUSPENDED = "Suspended"
    DELETED = "Deleted"
    UNKNOWN = "Unknown"
    WAITING_TO_PROVISION = "WaitingToProvision"

    __str__ = str.__str__


StatusSaaSManagerApplicationsApiOrStr: TypeAlias = Annotated[
    StatusSaaSManagerApplicationsApi | str, open_enum_validator(StatusSaaSManagerApplicationsApi)
]
