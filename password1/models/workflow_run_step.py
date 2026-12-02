from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status1_saa_s_manager_workflows_api import Status1SaaSManagerWorkflowsApiOrStr
from .step_completed_result import StepCompletedResult, StepCompletedResultDict
from .step_failed_result import StepFailedResult, StepFailedResultDict
from .step_waiting_result import StepWaitingResult, StepWaitingResultDict


class WorkflowRunStep(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: Optional[str] = UNSET
    """The step's unique ID."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The step type, e.g. "SendEmail", "Wait", "SetAppStatus"."""

    name: Optional[str] = UNSET
    """The step's name."""

    status: Optional[Status1SaaSManagerWorkflowsApiOrStr] = UNSET
    """The step's status."""

    completed: Optional[StepCompletedResult] = UNSET
    """Present when the step has completed; details of the result."""

    waiting: Optional[StepWaitingResult] = UNSET
    """Present when the step is waiting; details of what it is waiting for."""

    failed: Optional[StepFailedResult] = UNSET
    """Present when the step has failed; details of the failure."""


class WorkflowRunStepDict(TypedDict):
    id: NotRequired[str]
    type_: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[Status1SaaSManagerWorkflowsApiOrStr]
    completed: NotRequired[StepCompletedResultDict]
    waiting: NotRequired[StepWaitingResultDict]
    failed: NotRequired[StepFailedResultDict]
