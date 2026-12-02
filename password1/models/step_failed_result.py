from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class StepFailedResult(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    dtm: Optional[RFC3339DateTime] = UNSET
    """When the step failed (UTC)."""

    message: Optional[str] = UNSET
    """The failure message."""


class StepFailedResultDict(TypedDict):
    dtm: NotRequired[RFC3339DateTime]
    message: NotRequired[str]
