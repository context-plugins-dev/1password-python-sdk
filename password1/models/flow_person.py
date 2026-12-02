from __future__ import annotations

from typing import Any

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .person_info_flow import PersonInfoFlow, PersonInfoFlowDict


class FlowPerson(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: Optional[str] = UNSET
    """The person's unique ID."""

    name: Optional[str] = UNSET
    """The person's full name."""

    first_name: Optional[str] = Field(default=UNSET, alias="firstName")
    """The person's first name."""

    last_name: Optional[str] = Field(default=UNSET, alias="lastName")
    """The person's last name."""

    email: Optional[str] = UNSET
    """The person's email address."""

    employee_id: Optional[str] = Field(default=UNSET, alias="employeeId")
    """The person's employee ID."""

    location: Optional[str] = UNSET
    """The person's location."""

    job_title: Optional[str] = Field(default=UNSET, alias="jobTitle")
    """The person's job title."""

    team: Optional[str] = UNSET
    """The person's team."""

    start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startDate")
    """The person's start date."""

    leaving_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="leavingDate")
    """The person's leaving date."""

    line_manager: Optional[PersonInfoFlow] = Field(default=UNSET, alias="lineManager")
    """The person's line manager."""

    custom_fields: Optional[dict[str, Any]] = Field(default=UNSET, alias="customFields")
    """Custom field values, keyed by the field's name."""


class FlowPersonDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    first_name: NotRequired[str]
    last_name: NotRequired[str]
    email: NotRequired[str]
    employee_id: NotRequired[str]
    location: NotRequired[str]
    job_title: NotRequired[str]
    team: NotRequired[str]
    start_date: NotRequired[RFC3339DateTime]
    leaving_date: NotRequired[RFC3339DateTime]
    line_manager: NotRequired[PersonInfoFlowDict]
    custom_fields: NotRequired[dict[str, Any]]
