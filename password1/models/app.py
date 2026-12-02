from __future__ import annotations

from typing import Any

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .app_links import AppLinks, AppLinksDict
from .compact_vendor import CompactVendor, CompactVendorDict
from .enums.status_saa_s_manager_applications_api import StatusSaaSManagerApplicationsApiOrStr
from .license import License, LicenseDict
from .role import Role, RoleDict
from .tag_model import TagModel, TagModelDict
from .user_info import UserInfo, UserInfoDict


class App(SdkBaseModel):
    """An application"""

    model_config = ConfigDict(extra="forbid")

    id: Optional[str] = UNSET
    """The application's unique ID"""

    name: Optional[str] = UNSET
    """The application name"""

    description: Optional[str] = UNSET
    """A description of the application"""

    instance_name: Optional[str] = Field(default=UNSET, alias="instanceName")
    """The instance name, used to distinguish multiple instances of the same application"""

    status: Optional[StatusSaaSManagerApplicationsApiOrStr] = UNSET
    """The application's status in SaaS Manager."""

    risk_level: Optional[str] = Field(default=UNSET, alias="riskLevel")
    """Optional OAuth access risk level: Low, Medium or High"""

    vendor: Optional[CompactVendor] = UNSET
    """The application's vendor"""

    licenses: Optional[list[License]] = UNSET
    """The application's license plans"""

    custom_fields: Optional[dict[str, Any]] = Field(default=UNSET, alias="customFields")
    """Custom field values, keyed by the field's lookup key. Each value is the field's value directly: a string
    (text/single-select), a number, an ISO-8601 date, or an array of strings (multi-select)."""

    created_by: Optional[UserInfo] = Field(default=UNSET, alias="createdBy")
    """The user that created the application record"""

    created_dtm: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdDtm")
    """The timestamp for when the application record was created"""

    deleted: Optional[bool] = UNSET
    """Whether the application has been deleted"""

    last_modified_dtm: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDtm")
    """The timestamp for when the application record was last modified"""

    roles: Optional[list[Role]] = UNSET
    """The application's owner roles and their members"""

    is_global: Optional[bool] = Field(default=UNSET, alias="isGlobal")
    """Whether the application is recognised in the global application catalog"""

    main_category: Optional[TagModel] = Field(default=UNSET, alias="mainCategory")
    """The application's primary category"""

    other_categories: Optional[list[TagModel]] = Field(default=UNSET, alias="otherCategories")
    """The application's additional categories"""

    domains: Optional[list[str]] = UNSET
    """The application's domains"""

    logo_url: Optional[str] = Field(default=UNSET, alias="logoUrl")
    """A URL for the application's logo"""

    sign_on_url: Optional[str] = Field(default=UNSET, alias="signOnUrl")
    """The application's single sign-on URL"""

    links: Optional[AppLinks] = UNSET
    """Links to pages containing application details"""


class AppDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    instance_name: NotRequired[str]
    status: NotRequired[StatusSaaSManagerApplicationsApiOrStr]
    risk_level: NotRequired[str]
    vendor: NotRequired[CompactVendorDict]
    licenses: NotRequired[list[LicenseDict]]
    custom_fields: NotRequired[dict[str, Any]]
    created_by: NotRequired[UserInfoDict]
    created_dtm: NotRequired[RFC3339DateTime]
    deleted: NotRequired[bool]
    last_modified_dtm: NotRequired[RFC3339DateTime]
    roles: NotRequired[list[RoleDict]]
    is_global: NotRequired[bool]
    main_category: NotRequired[TagModelDict]
    other_categories: NotRequired[list[TagModelDict]]
    domains: NotRequired[list[str]]
    logo_url: NotRequired[str]
    sign_on_url: NotRequired[str]
    links: NotRequired[AppLinksDict]
