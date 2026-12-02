from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FlowApp(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: Optional[str] = UNSET
    """The application's unique ID."""

    name: Optional[str] = UNSET
    """The application's name."""


class FlowAppDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
