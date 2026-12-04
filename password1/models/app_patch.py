from __future__ import annotations

from typing import Any

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .compact_vendor import CompactVendor, CompactVendorDict
from .enums.status_app_patch import StatusAppPatchOrStr
from .license import License, LicenseDict
from .role import Role, RoleDict
from .user_info import UserInfo, UserInfoDict


class AppPatch(SdkBaseModel):
    """Selected application fields to update. Omitted fields are left unchanged; fields set to null are cleared."""

    model_config = ConfigDict(extra="forbid")

    id: OptionalNullable[str] = UNSET
    """The application's unique ID"""

    name: OptionalNullable[str] = UNSET
    """The application name (read-only; derived from the underlying global application)"""

    instance_name: OptionalNullable[str] = Field(default=UNSET, alias="instanceName")
    """The instance name, used to distinguish multiple instances of the same application"""

    status: OptionalNullable[StatusAppPatchOrStr] = UNSET
    """The application's status, e.g. New, InReview, Managed, Accepted, Ignored, PlanToClose, Closed"""

    roles: OptionalNullable[list[Role]] = UNSET
    """Replace the application's owner roles. Members are matched by ID, email or name."""

    risk_level: OptionalNullable[str] = Field(default=UNSET, alias="riskLevel")
    """Optional OAuth access risk level: Low, Medium or High"""

    vendor: Optional[CompactVendor] = UNSET
    """The application's vendor"""

    licenses: OptionalNullable[list[License]] = UNSET
    """The application's license plans"""

    custom_fields: OptionalNullable[dict[str, Any]] = Field(default=UNSET, alias="customFields")
    """Custom field values to set, keyed by the field's lookup key"""

    created_by: Optional[UserInfo] = Field(default=UNSET, alias="createdBy")
    """The user that created the application record"""

    created_dtm: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="createdDtm")
    """The timestamp for when the application record was created"""

    last_modified_by: Optional[UserInfo] = Field(default=UNSET, alias="lastModifiedBy")
    """The user that last modified the application record"""

    last_modified_dtm: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDtm")
    """The timestamp for when the application record was last modified"""


class AppPatchDict(TypedDict):
    id: NotRequired[str | None]
    name: NotRequired[str | None]
    instance_name: NotRequired[str | None]
    status: NotRequired[StatusAppPatchOrStr | None]
    roles: NotRequired[list[RoleDict] | None]
    risk_level: NotRequired[str | None]
    vendor: NotRequired[CompactVendorDict]
    licenses: NotRequired[list[LicenseDict] | None]
    custom_fields: NotRequired[dict[str, Any] | None]
    created_by: NotRequired[UserInfoDict]
    created_dtm: NotRequired[RFC3339DateTime | None]
    last_modified_by: NotRequired[UserInfoDict]
    last_modified_dtm: NotRequired[RFC3339DateTime | None]
