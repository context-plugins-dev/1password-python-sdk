from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status1_password_connect_server_health_api import Status1PasswordConnectServerHealthApiOrStr


class Dependency(SdkBaseModel):
    service: Optional[str] = UNSET
    """The name of the dependency service."""

    status: Optional[Status1PasswordConnectServerHealthApiOrStr] = UNSET
    """The status of the dependency."""

    message: Optional[str] = UNSET
    """Additional information about the dependency status."""


class DependencyDict(TypedDict):
    service: NotRequired[str]
    status: NotRequired[Status1PasswordConnectServerHealthApiOrStr]
    message: NotRequired[str]
