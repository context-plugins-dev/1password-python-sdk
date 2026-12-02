from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class RoleMember(SdkBaseModel):
    """A member of a role"""

    model_config = ConfigDict(extra="forbid")

    user_id: OptionalNullable[str] = Field(default=UNSET, alias="userId")
    """The user's id"""

    name: OptionalNullable[str] = UNSET
    """The user's name"""

    email: OptionalNullable[str] = UNSET
    """The user's e-mail address"""


class RoleMemberDict(TypedDict):
    user_id: NotRequired[str | None]
    name: NotRequired[str | None]
    email: NotRequired[str | None]
