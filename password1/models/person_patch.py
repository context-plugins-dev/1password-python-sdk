from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .enums.person_type import PersonTypeOrStr
from .team import Team, TeamDict


class PersonPatch(SdkBaseModel):
    """Selected person fields to update. Omitted fields are left unchanged; fields set to null are cleared."""

    model_config = ConfigDict(extra="forbid")

    first_name: OptionalNullable[str] = Field(default=UNSET, alias="firstName")
    """First name"""

    last_name: OptionalNullable[str] = Field(default=UNSET, alias="lastName")
    """Last name"""

    email: OptionalNullable[str] = UNSET
    """Primary email address"""

    aliases: OptionalNullable[list[str]] = UNSET
    """Additional email addresses linked to this person"""

    employee_id: OptionalNullable[str] = Field(default=UNSET, alias="employeeId")
    """Employee ID"""

    employee_type: OptionalNullable[str] = Field(default=UNSET, alias="employeeType")
    """A free-text employee type (e.g. full-time, part-time). Distinct from personType."""

    person_type: Optional[PersonTypeOrStr] = Field(default=UNSET, alias="personType")
    """Classifies the person: Employee, Contractor, ServiceAccount or External. Distinct from the free-text
    employeeType."""

    job_title: OptionalNullable[str] = Field(default=UNSET, alias="jobTitle")
    """Job title"""

    location: OptionalNullable[str] = UNSET
    """A description of the person's location. A matching location is found or created."""

    cost_center: OptionalNullable[str] = Field(default=UNSET, alias="costCenter")
    """Cost center. A matching cost center is found or created."""

    start_date: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="startDate")
    """(ISO format) Date the person joined the organization. Pass null to clear."""

    leaving_date: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="leavingDate")
    """(ISO format) Date the person left, or is due to leave, the organization. Pass null to clear."""

    login_name: OptionalNullable[str] = Field(default=UNSET, alias="loginName")
    """The person's login name on the local domain, used by the Browser Extension Helper."""

    team_ids: OptionalNullable[list[str]] = Field(default=UNSET, alias="teamIds")
    """Replace the person's team memberships by team ID. Mutually exclusive with teams."""

    teams: OptionalNullable[list[Team]] = UNSET
    """Replace the person's team memberships by team (ID or name). Mutually exclusive with teamIds."""

    line_manager_email: OptionalNullable[str] = Field(default=UNSET, alias="lineManagerEmail")
    """Set the line manager by email address. Mutually exclusive with lineManagerId."""

    line_manager_id: OptionalNullable[str] = Field(default=UNSET, alias="lineManagerId")
    """Set the line manager by SaaS Manager person ID. Mutually exclusive with lineManagerEmail."""


class PersonPatchDict(TypedDict):
    first_name: NotRequired[str | None]
    last_name: NotRequired[str | None]
    email: NotRequired[str | None]
    aliases: NotRequired[list[str] | None]
    employee_id: NotRequired[str | None]
    employee_type: NotRequired[str | None]
    person_type: NotRequired[PersonTypeOrStr]
    job_title: NotRequired[str | None]
    location: NotRequired[str | None]
    cost_center: NotRequired[str | None]
    start_date: NotRequired[RFC3339DateTime | None]
    leaving_date: NotRequired[RFC3339DateTime | None]
    login_name: NotRequired[str | None]
    team_ids: NotRequired[list[str] | None]
    teams: NotRequired[list[TeamDict] | None]
    line_manager_email: NotRequired[str | None]
    line_manager_id: NotRequired[str | None]
