from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .role_member import RoleMember, RoleMemberDict


class Role(SdkBaseModel):
    """A role"""

    model_config = ConfigDict(extra="forbid")

    name: Optional[str] = UNSET
    """The role name"""

    members: Optional[list[RoleMember]] = UNSET
    """Users who possess this role"""


class RoleDict(TypedDict):
    name: NotRequired[str]
    members: NotRequired[list[RoleMemberDict]]
