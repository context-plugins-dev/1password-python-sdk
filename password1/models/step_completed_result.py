from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .flow_item_scope import FlowItemScope, FlowItemScopeDict


class StepCompletedResult(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    dtm: Optional[RFC3339DateTime] = UNSET
    """When the step completed (UTC)."""

    next_step_ids: Optional[list[str]] = Field(default=UNSET, alias="nextStepIds")
    """The IDs of the steps that run next."""

    new_context: Optional[FlowItemScope] = Field(default=UNSET, alias="newContext")
    """The run context after the step completed, if the step changed it."""


class StepCompletedResultDict(TypedDict):
    dtm: NotRequired[RFC3339DateTime]
    next_step_ids: NotRequired[list[str]]
    new_context: NotRequired[FlowItemScopeDict]
