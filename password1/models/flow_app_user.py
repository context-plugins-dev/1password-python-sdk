from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FlowAppUser(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: Optional[str] = UNSET
    """The application account's unique ID."""

    app_id: Optional[str] = Field(default=UNSET, alias="appId")
    """The ID of the application the account belongs to."""

    app_name: Optional[str] = Field(default=UNSET, alias="appName")
    """The name of the application the account belongs to."""

    app_instance_name: Optional[str] = Field(default=UNSET, alias="appInstanceName")
    """The instance name of the application, if it has one."""

    user_id: Optional[str] = Field(default=UNSET, alias="userId")
    """The ID of the SaaS Manager user the account is matched to."""

    user_name: Optional[str] = Field(default=UNSET, alias="userName")
    """The account's user name."""

    user_email: Optional[str] = Field(default=UNSET, alias="userEmail")
    """The account's email address."""

    primary_external_id: Optional[str] = Field(default=UNSET, alias="primaryExternalId")
    """The account's primary external ID, as held by the application."""

    primary_external_email: Optional[str] = Field(default=UNSET, alias="primaryExternalEmail")
    """The account's primary external email address, as held by the application."""


class FlowAppUserDict(TypedDict):
    id: NotRequired[str]
    app_id: NotRequired[str]
    app_name: NotRequired[str]
    app_instance_name: NotRequired[str]
    user_id: NotRequired[str]
    user_name: NotRequired[str]
    user_email: NotRequired[str]
    primary_external_id: NotRequired[str]
    primary_external_email: NotRequired[str]
