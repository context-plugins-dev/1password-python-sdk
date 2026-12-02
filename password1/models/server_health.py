from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dependency import Dependency, DependencyDict


class ServerHealth(SdkBaseModel):
    """Represents the health status of the Connect server and its dependencies."""

    name: Optional[str] = UNSET
    """The name of the Connect server."""

    version: Optional[str] = UNSET
    """The version of the Connect server."""

    dependencies: Optional[list[Dependency]] = UNSET
    """The health status of server dependencies."""


class ServerHealthDict(TypedDict):
    name: NotRequired[str]
    version: NotRequired[str]
    dependencies: NotRequired[list[DependencyDict]]
