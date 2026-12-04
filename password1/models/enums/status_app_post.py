from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAppPost(str, Enum):
    """The application's status. Defaults to New."""

    NEW = "New"
    IN_REVIEW = "InReview"
    MANAGED = "Managed"
    ACCEPTED = "Accepted"
    IGNORED = "Ignored"
    PLAN_TO_CLOSE = "PlanToClose"
    CLOSED = "Closed"

    __str__ = str.__str__


StatusAppPostOrStr: TypeAlias = Annotated[StatusAppPost | str, open_enum_validator(StatusAppPost)]
