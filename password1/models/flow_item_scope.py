from __future__ import annotations

from typing import Any

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .flow_app import FlowApp, FlowAppDict
from .flow_app_user import FlowAppUser, FlowAppUserDict
from .flow_person import FlowPerson, FlowPersonDict
from .flow_task import FlowTask, FlowTaskDict


class FlowItemScope(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    person: Optional[FlowPerson] = UNSET
    """The single person the run operates on, if any."""

    people: Optional[list[FlowPerson]] = UNSET
    """The set of people the run operates on, if any."""

    app: Optional[FlowApp] = UNSET
    """The single application the run operates on, if any."""

    apps: Optional[list[FlowApp]] = UNSET
    """The set of applications the run operates on, if any."""

    app_user: Optional[FlowAppUser] = Field(default=UNSET, alias="appUser")
    """The single application account the run operates on, if any."""

    app_users: Optional[list[FlowAppUser]] = Field(default=UNSET, alias="appUsers")
    """The set of application accounts the run operates on, if any."""

    task: Optional[FlowTask] = UNSET
    """The task the run operates on, if any."""

    variables: Optional[dict[str, Any]] = UNSET
    """The requested workflow variable values, keyed by variable ID. Only returned for variables named in the
    "variables" query parameter."""


class FlowItemScopeDict(TypedDict):
    person: NotRequired[FlowPersonDict]
    people: NotRequired[list[FlowPersonDict]]
    app: NotRequired[FlowAppDict]
    apps: NotRequired[list[FlowAppDict]]
    app_user: NotRequired[FlowAppUserDict]
    app_users: NotRequired[list[FlowAppUserDict]]
    task: NotRequired[FlowTaskDict]
    variables: NotRequired[dict[str, Any]]
