from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status2(str, Enum):
    """The application's status. Defaults to New."""

    NEW = "New"
    IN_REVIEW = "InReview"
    MANAGED = "Managed"
    ACCEPTED = "Accepted"
    IGNORED = "Ignored"
    PLAN_TO_CLOSE = "PlanToClose"
    CLOSED = "Closed"

    __str__ = str.__str__


Status2OrStr: TypeAlias = Annotated[Status2 | str, open_enum_validator(Status2)]
