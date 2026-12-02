from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSaaSManagerApplicationsApi(str, Enum):
    """The application's status in SaaS Manager."""

    NEW = "New"
    IN_REVIEW = "InReview"
    MANAGED = "Managed"
    ACCEPTED = "Accepted"
    IGNORED = "Ignored"
    PLAN_TO_CLOSE = "PlanToClose"
    CLOSED = "Closed"

    __str__ = str.__str__


StatusSaaSManagerApplicationsApiOrStr: TypeAlias = Annotated[
    StatusSaaSManagerApplicationsApi | str, open_enum_validator(StatusSaaSManagerApplicationsApi)
]
