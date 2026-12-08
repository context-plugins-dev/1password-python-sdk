from __future__ import annotations

from uuid import UUID

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Actor(SdkBaseModel):
    id: Optional[UUID] = UNSET
    account: Optional[str] = UNSET
    jti: Optional[str] = UNSET
    user_agent: Optional[str] = Field(default=UNSET, alias="userAgent")
    request_ip: Optional[str] = Field(default=UNSET, alias="requestIp")


class ActorDict(TypedDict):
    id: NotRequired[UUID]
    account: NotRequired[str]
    jti: NotRequired[str]
    user_agent: NotRequired[str]
    request_ip: NotRequired[str]
