from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAppPatch(str, Enum):
    """The application's status, e.g. New, InReview, Managed, Accepted, Ignored, PlanToClose, Closed"""

    NEW = "New"
    IN_REVIEW = "InReview"
    MANAGED = "Managed"
    ACCEPTED = "Accepted"
    IGNORED = "Ignored"
    PLAN_TO_CLOSE = "PlanToClose"
    CLOSED = "Closed"

    __str__ = str.__str__


StatusAppPatchOrStr: TypeAlias = Annotated[StatusAppPatch | str, open_enum_validator(StatusAppPatch)]
