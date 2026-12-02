from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status3(str, Enum):
    """The application's status, e.g. New, InReview, Managed, Accepted, Ignored, PlanToClose, Closed"""

    NEW = "New"
    IN_REVIEW = "InReview"
    MANAGED = "Managed"
    ACCEPTED = "Accepted"
    IGNORED = "Ignored"
    PLAN_TO_CLOSE = "PlanToClose"
    CLOSED = "Closed"

    __str__ = str.__str__


Status3OrStr: TypeAlias = Annotated[Status3 | str, open_enum_validator(Status3)]
