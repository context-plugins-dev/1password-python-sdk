from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class Session(SdkBaseModel):
    """Information about the session in which the action occurred."""

    uuid: Optional[UUID] = UNSET
    """The UUID of the session."""

    login_time: Optional[RFC3339DateTime] = UNSET
    """When the session was created."""

    device_uuid: Optional[UUID] = UNSET
    """The UUID of the device used."""

    ip: Optional[str] = UNSET
    """The IP address of the client."""


class SessionDict(TypedDict):
    uuid: NotRequired[UUID]
    login_time: NotRequired[RFC3339DateTime]
    device_uuid: NotRequired[UUID]
    ip: NotRequired[str]
