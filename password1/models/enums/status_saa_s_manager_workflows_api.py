from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSaaSManagerWorkflowsApi(str, Enum):
    """The run's status."""

    IN_PROGRESS = "InProgress"
    WAITING = "Waiting"
    FAILED = "Failed"
    COMPLETED = "Completed"
    TERMINATED = "Terminated"

    __str__ = str.__str__


StatusSaaSManagerWorkflowsApiOrStr: TypeAlias = Annotated[
    StatusSaaSManagerWorkflowsApi | str, open_enum_validator(StatusSaaSManagerWorkflowsApi)
]
