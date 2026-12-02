from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .person_info_flow import PersonInfoFlow, PersonInfoFlowDict


class FlowTask(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: Optional[str] = UNSET
    """The task's unique ID."""

    task_type_id: Optional[str] = Field(default=UNSET, alias="taskTypeId")
    """The ID of the task's type."""

    applies_to_type: Optional[str] = Field(default=UNSET, alias="appliesToType")
    """What the task applies to, e.g. "Vendor", "Application", "User", "Nothing"."""

    applies_to_item_id: Optional[str] = Field(default=UNSET, alias="appliesToItemId")
    """The ID of the item the task applies to."""

    status: Optional[str] = UNSET
    """The task's status."""

    applies_to_item_name: Optional[str] = Field(default=UNSET, alias="appliesToItemName")
    """The name of the item the task applies to."""

    title: Optional[str] = UNSET
    """The task's title."""

    description: Optional[str] = UNSET
    """The task's description."""

    owner: Optional[PersonInfoFlow] = UNSET
    """The task's owner."""

    assigned_to: Optional[PersonInfoFlow] = Field(default=UNSET, alias="assignedTo")
    """The person the task is assigned to."""

    due_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="dueDate")
    """The task's due date."""


class FlowTaskDict(TypedDict):
    id: NotRequired[str]
    task_type_id: NotRequired[str]
    applies_to_type: NotRequired[str]
    applies_to_item_id: NotRequired[str]
    status: NotRequired[str]
    applies_to_item_name: NotRequired[str]
    title: NotRequired[str]
    description: NotRequired[str]
    owner: NotRequired[PersonInfoFlowDict]
    assigned_to: NotRequired[PersonInfoFlowDict]
    due_date: NotRequired[RFC3339DateTime]
