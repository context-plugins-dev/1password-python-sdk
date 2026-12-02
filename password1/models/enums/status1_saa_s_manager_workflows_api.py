from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status1SaaSManagerWorkflowsApi(str, Enum):
    """The step's status."""

    NOT_STARTED = "NotStarted"
    IN_PROGRESS = "InProgress"
    WAITING = "Waiting"
    FAILED = "Failed"
    COMPLETED = "Completed"
    SKIPPED = "Skipped"
    SKIPPED_WITH_ERROR = "SkippedWithError"

    __str__ = str.__str__


Status1SaaSManagerWorkflowsApiOrStr: TypeAlias = Annotated[
    Status1SaaSManagerWorkflowsApi | str, open_enum_validator(Status1SaaSManagerWorkflowsApi)
]
