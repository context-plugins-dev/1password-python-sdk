from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class UserInfo(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    user_id: OptionalNullable[str] = Field(default=UNSET, alias="userId")
    name: OptionalNullable[str] = UNSET
    email: OptionalNullable[str] = UNSET


class UserInfoDict(TypedDict):
    user_id: NotRequired[str | None]
    name: NotRequired[str | None]
    email: NotRequired[str | None]
