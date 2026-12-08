from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_app_account import StatusAppAccountOrStr


class AppAccountSaaSManagerPeopleApi(SdkBaseModel):
    """An account (user) on an application"""

    model_config = ConfigDict(extra="forbid")

    id: Optional[str] = UNSET
    """The account's unique ID"""

    name: Optional[str] = UNSET
    """The account holder's name"""

    email: Optional[str] = UNSET
    """The account's email address"""

    status: Optional[StatusAppAccountOrStr] = UNSET
    """The account's status on the application"""

    last_login_dtm: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastLoginDtm")
    """The timestamp of the account's last login"""

    deleted: Optional[bool] = UNSET
    """Whether the account has been deleted"""

    last_modified_dtm: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDtm")
    """The timestamp for when the account record was last modified"""


class AppAccountSaaSManagerPeopleApiDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    email: NotRequired[str]
    status: NotRequired[StatusAppAccountOrStr]
    last_login_dtm: NotRequired[RFC3339DateTime]
    deleted: NotRequired[bool]
    last_modified_dtm: NotRequired[RFC3339DateTime]
