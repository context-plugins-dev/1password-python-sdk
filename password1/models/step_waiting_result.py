from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .step_waiting_action import StepWaitingAction, StepWaitingActionDict


class StepWaitingResult(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    dtm: Optional[RFC3339DateTime] = UNSET
    """When the step started waiting (UTC)."""

    until: Optional[RFC3339DateTime] = UNSET
    """If the step is waiting on a timer, when it will resume (UTC)."""

    actions: Optional[list[StepWaitingAction]] = UNSET
    """The signals that can be fired on this step to make the run continue."""


class StepWaitingResultDict(TypedDict):
    dtm: NotRequired[RFC3339DateTime]
    until: NotRequired[RFC3339DateTime]
    actions: NotRequired[list[StepWaitingActionDict]]
