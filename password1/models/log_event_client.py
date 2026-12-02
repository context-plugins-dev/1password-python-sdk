from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LogEventClient(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    ip_address: Optional[str] = Field(default=UNSET, alias="ipAddress")
    """The IP address from which the event originated."""


class LogEventClientDict(TypedDict):
    ip_address: NotRequired[str]
