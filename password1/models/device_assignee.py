from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class DeviceAssignee(SdkBaseModel):
    """The person an asset is assigned to"""

    model_config = ConfigDict(extra="forbid")

    user_id: OptionalNullable[str] = Field(default=UNSET, alias="userId")
    """The assignee's SaaS Manager person ID"""

    name: OptionalNullable[str] = UNSET
    """The assignee's name"""

    email: OptionalNullable[str] = UNSET
    """The assignee's email address"""


class DeviceAssigneeDict(TypedDict):
    user_id: NotRequired[str | None]
    name: NotRequired[str | None]
    email: NotRequired[str | None]
