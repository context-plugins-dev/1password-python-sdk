from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_saa_s_manager_workflows_api import StatusSaaSManagerWorkflowsApiOrStr
from .flow_item_scope import FlowItemScope, FlowItemScopeDict
from .user_info_flow import UserInfoFlow, UserInfoFlowDict
from .workflow_run_step import WorkflowRunStep, WorkflowRunStepDict


class WorkflowRun(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: Optional[str] = UNSET
    """The run's unique ID."""

    name: Optional[str] = UNSET
    """The run's name."""

    status: Optional[StatusSaaSManagerWorkflowsApiOrStr] = UNSET
    """The run's status."""

    created_by: Optional[UserInfoFlow] = Field(default=UNSET, alias="createdBy")
    """The user who created (started) the run."""

    created_dtm: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdDtm")
    """When the run was created (UTC)."""

    deleted: Optional[bool] = UNSET
    """Whether the run has been deleted. Deleted runs are excluded unless the filter references this field."""

    last_modified_dtm: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDtm")
    """When the run was last modified (UTC)."""

    context: Optional[FlowItemScope] = UNSET
    """The context (the people, applications, accounts, task and variables) the run operates on."""

    waiting_until_dtm: Optional[RFC3339DateTime] = Field(default=UNSET, alias="waitingUntilDtm")
    """If the run is waiting, the time it is waiting until (UTC)."""

    trigger: Optional[WorkflowRunStep] = UNSET
    """The trigger step's state for this run."""

    steps: Optional[list[WorkflowRunStep]] = UNSET
    """The state of each step in the run."""


class WorkflowRunDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[StatusSaaSManagerWorkflowsApiOrStr]
    created_by: NotRequired[UserInfoFlowDict]
    created_dtm: NotRequired[RFC3339DateTime]
    deleted: NotRequired[bool]
    last_modified_dtm: NotRequired[RFC3339DateTime]
    context: NotRequired[FlowItemScopeDict]
    waiting_until_dtm: NotRequired[RFC3339DateTime]
    trigger: NotRequired[WorkflowRunStepDict]
    steps: NotRequired[list[WorkflowRunStepDict]]
