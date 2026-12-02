from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .app_account import AppAccount, AppAccountDict
from .enums.status_saa_s_manager_applications_api import StatusSaaSManagerApplicationsApiOrStr


class PersonApp(SdkBaseModel):
    """An application a person has an account on"""

    model_config = ConfigDict(extra="forbid")

    id: Optional[str] = UNSET
    """The application's unique ID"""

    name: Optional[str] = UNSET
    """The application name"""

    status: Optional[StatusSaaSManagerApplicationsApiOrStr] = UNSET
    """The application's status in SaaS Manager."""

    app_user: Optional[AppAccount] = Field(default=UNSET, alias="appUser")
    """The person's account on the application"""


class PersonAppDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[StatusSaaSManagerApplicationsApiOrStr]
    app_user: NotRequired[AppAccountDict]
