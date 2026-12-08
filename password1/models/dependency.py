from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status1_password_connect_health_api import Status1PasswordConnectHealthApiOrStr


class Dependency(SdkBaseModel):
    service: Optional[str] = UNSET
    """The name of the dependency service."""

    status: Optional[Status1PasswordConnectHealthApiOrStr] = UNSET
    """The status of the dependency."""

    message: Optional[str] = UNSET
    """Additional information about the dependency status."""


class DependencyDict(TypedDict):
    service: NotRequired[str]
    status: NotRequired[Status1PasswordConnectHealthApiOrStr]
    message: NotRequired[str]
