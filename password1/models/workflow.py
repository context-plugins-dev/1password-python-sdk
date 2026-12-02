from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .user_info_flow import UserInfoFlow, UserInfoFlowDict
from .workflow_step import WorkflowStep, WorkflowStepDict


class Workflow(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: Optional[str] = UNSET
    """The workflow's unique ID."""

    name: Optional[str] = UNSET
    """The workflow's name."""

    description: Optional[str] = UNSET
    """The workflow's description."""

    enabled: Optional[bool] = UNSET
    """Whether the workflow is enabled and can run."""

    created_by: Optional[UserInfoFlow] = Field(default=UNSET, alias="createdBy")
    """The user who created the workflow."""

    created_dtm: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdDtm")
    """When the workflow was created (UTC)."""

    deleted: Optional[bool] = UNSET
    """Whether the workflow has been deleted. Deleted workflows are excluded unless the filter references this field."""

    last_modified_by: Optional[UserInfoFlow] = Field(default=UNSET, alias="lastModifiedBy")
    """The user who last modified the workflow."""

    last_modified_dtm: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDtm")
    """When the workflow was last modified (UTC)."""

    trigger: Optional[WorkflowStep] = UNSET
    """The trigger that starts the workflow."""

    steps: Optional[list[WorkflowStep]] = UNSET
    """The steps that make up the workflow."""


class WorkflowDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    enabled: NotRequired[bool]
    created_by: NotRequired[UserInfoFlowDict]
    created_dtm: NotRequired[RFC3339DateTime]
    deleted: NotRequired[bool]
    last_modified_by: NotRequired[UserInfoFlowDict]
    last_modified_dtm: NotRequired[RFC3339DateTime]
    trigger: NotRequired[WorkflowStepDict]
    steps: NotRequired[list[WorkflowStepDict]]
