from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceDependency(SdkBaseModel):
    """The state of a registered server dependency."""

    service: Optional[str] = UNSET
    status: Optional[str] = UNSET
    message: Optional[str] = UNSET
    """Human-readable message for explaining the current state."""


class ServiceDependencyDict(TypedDict):
    service: NotRequired[str]
    status: NotRequired[str]
    message: NotRequired[str]
