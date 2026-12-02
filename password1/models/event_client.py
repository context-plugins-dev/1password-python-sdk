from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventClient(SdkBaseModel):
    """Information about the client application used in an event."""

    app_name: Optional[str] = UNSET
    """The name of the 1Password application."""

    app_version: Optional[str] = UNSET
    """The version of the application."""

    platform_name: Optional[str] = UNSET
    """The name of the operating system platform."""

    platform_version: Optional[str] = UNSET
    """The version of the operating system."""

    os_name: Optional[str] = UNSET
    """The name of the operating system."""

    os_version: Optional[str] = UNSET
    """The version of the operating system."""

    ip: Optional[str] = UNSET
    """The IP address of the client."""


class EventClientDict(TypedDict):
    app_name: NotRequired[str]
    app_version: NotRequired[str]
    platform_name: NotRequired[str]
    platform_version: NotRequired[str]
    os_name: NotRequired[str]
    os_version: NotRequired[str]
    ip: NotRequired[str]
