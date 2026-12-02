from __future__ import annotations

from uuid import UUID

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Actor(SdkBaseModel):
    """The actor who made the request."""

    id: Optional[UUID] = UNSET
    """The unique identifier of the actor."""

    account: Optional[str] = UNSET
    """The account associated with the actor."""

    jti: Optional[str] = UNSET
    """The JWT token identifier."""

    user_agent: Optional[str] = Field(default=UNSET, alias="userAgent")
    """The user agent string of the client."""

    request_ip: Optional[str] = Field(default=UNSET, alias="requestIp")
    """The IP address of the client."""


class ActorDict(TypedDict):
    id: NotRequired[UUID]
    account: NotRequired[str]
    jti: NotRequired[str]
    user_agent: NotRequired[str]
    request_ip: NotRequired[str]
