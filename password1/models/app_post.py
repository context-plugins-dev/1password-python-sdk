from __future__ import annotations

from typing import Any

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel
from .enums.status_app_post import StatusAppPostOrStr
from .role import Role, RoleDict


class AppPost(SdkBaseModel):
    """The details used to create an application"""

    model_config = ConfigDict(extra="forbid")

    global_app_id: OptionalNullable[str] = Field(default=UNSET, alias="globalAppId")
    """The ID of the application in the global application catalog. Provide this or globalAppName (exactly one)."""

    global_app_name: OptionalNullable[str] = Field(default=UNSET, alias="globalAppName")
    """The name of the application in the global application catalog. Provide this or globalAppId (exactly one)."""

    vendor_id: OptionalNullable[str] = Field(default=UNSET, alias="vendorId")
    """Not used; supply vendorName instead."""

    vendor_name: OptionalNullable[str] = Field(default=UNSET, alias="vendorName")
    """The vendor name. Required when globalAppName does not match a global application; a local vendor is created."""

    instance_name: OptionalNullable[str] = Field(default=UNSET, alias="instanceName")
    """The instance name, used to distinguish multiple instances of the same application"""

    status: OptionalNullable[StatusAppPostOrStr] = UNSET
    """The application's status. Defaults to New."""

    roles: OptionalNullable[list[Role]] = UNSET
    """The application's owner roles and their members. Members are matched by ID, email or name."""

    custom_fields: OptionalNullable[dict[str, Any]] = Field(default=UNSET, alias="customFields")
    """Custom field values, keyed by the field's lookup key"""


class AppPostDict(TypedDict):
    global_app_id: NotRequired[str | None]
    global_app_name: NotRequired[str | None]
    vendor_id: NotRequired[str | None]
    vendor_name: NotRequired[str | None]
    instance_name: NotRequired[str | None]
    status: NotRequired[StatusAppPostOrStr | None]
    roles: NotRequired[list[RoleDict] | None]
    custom_fields: NotRequired[dict[str, Any] | None]
