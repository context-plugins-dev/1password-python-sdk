from __future__ import annotations

from uuid import UUID

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .actor import Actor, ActorDict
from .enums.action import ActionOrStr
from .enums.result import ResultOrStr
from .resource import Resource, ResourceDict


class ApiRequest(SdkBaseModel):
    """Represents a request that was made to the API. Including what Token was used and what resource was accessed."""

    request_id: Optional[UUID] = Field(default=UNSET, alias="requestId")
    """The unique id used to identify a single request."""

    timestamp: Optional[RFC3339DateTime] = UNSET
    """The time at which the request was processed by the server."""

    action: Optional[ActionOrStr] = UNSET
    result: Optional[ResultOrStr] = UNSET
    actor: Optional[Actor] = UNSET
    resource: Optional[Resource] = UNSET


class ApiRequestDict(TypedDict):
    request_id: NotRequired[UUID]
    timestamp: NotRequired[RFC3339DateTime]
    action: NotRequired[ActionOrStr]
    result: NotRequired[ResultOrStr]
    actor: NotRequired[ActorDict]
    resource: NotRequired[ResourceDict]
