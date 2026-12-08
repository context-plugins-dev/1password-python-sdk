from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .service_dependency import ServiceDependency, ServiceDependencyDict


class HealthResponse(SdkBaseModel):
    name: str
    version: str
    """The Connect server's version"""

    dependencies: Optional[list[ServiceDependency]] = UNSET


class HealthResponseDict(TypedDict):
    name: str
    version: str
    dependencies: NotRequired[list[ServiceDependencyDict]]
