from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UserInfoFlow(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    user_id: Optional[str] = Field(default=UNSET, alias="userId")
    name: Optional[str] = UNSET
    email: Optional[str] = UNSET


class UserInfoFlowDict(TypedDict):
    user_id: NotRequired[str]
    name: NotRequired[str]
    email: NotRequired[str]
