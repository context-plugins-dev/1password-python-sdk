from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StepWaitingAction(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    name: Optional[str] = UNSET
    """The signal's name, e.g. "Approve" or "Reject"."""

    href: Optional[str] = UNSET
    """The URL to POST to in order to fire this signal and continue the run."""


class StepWaitingActionDict(TypedDict):
    name: NotRequired[str]
    href: NotRequired[str]
