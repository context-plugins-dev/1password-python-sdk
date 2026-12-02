from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LogEventTarget(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: Optional[str] = UNSET
    """The SaaS Manager ID of the target."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of the target, e.g. "User", "CustomerIntegration", "CustomerApp" or "ApiClient"."""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The display name of the target."""

    alternate_id: Optional[str] = Field(default=UNSET, alias="alternateId")
    """An alternate identifier for the target, typically the target's email address."""


class LogEventTargetDict(TypedDict):
    id: NotRequired[str]
    type_: NotRequired[str]
    display_name: NotRequired[str]
    alternate_id: NotRequired[str]
