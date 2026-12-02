from __future__ import annotations

from uuid import UUID

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .actor import Actor, ActorDict
from .enums.result import ResultOrStr
from .resource import Resource, ResourceDict


class ApiRequest(SdkBaseModel):
    """Represents a record of an API request made to the Connect server."""

    request_id: Optional[UUID] = Field(default=UNSET, alias="requestId")
    """The unique identifier for the API request."""

    timestamp: Optional[RFC3339DateTime] = UNSET
    """When the request was made."""

    action: Optional[str] = UNSET
    """The HTTP method of the request."""

    result: Optional[ResultOrStr] = UNSET
    """The result status of the request."""

    actor: Optional[Actor] = UNSET
    """The actor who made the request."""

    resource: Optional[Resource] = UNSET
    """The resource that was accessed."""


class ApiRequestDict(TypedDict):
    request_id: NotRequired[UUID]
    timestamp: NotRequired[RFC3339DateTime]
    action: NotRequired[str]
    result: NotRequired[ResultOrStr]
    actor: NotRequired[ActorDict]
    resource: NotRequired[ResourceDict]
