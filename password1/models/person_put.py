from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .address_details import AddressDetails, AddressDetailsDict
from .enums.person_status import PersonStatusOrStr
from .enums.person_type import PersonTypeOrStr
from .person_custom_field_value import PersonCustomFieldValue, PersonCustomFieldValueDict
from .person_info import PersonInfo, PersonInfoDict
from .team import Team, TeamDict
from .user_info import UserInfo, UserInfoDict


class PersonPut(SdkBaseModel):
    """The details used to create or replace a person"""

    model_config = ConfigDict(extra="forbid")

    id: OptionalNullable[str] = UNSET
    """The person's SaaS Manager ID. May be supplied here instead of in the route; must match the route id if both are
    given."""

    team_ids: OptionalNullable[list[str]] = Field(default=UNSET, alias="teamIds")
    """Team memberships by team ID. Mutually exclusive with teams."""

    line_manager_email: OptionalNullable[str] = Field(default=UNSET, alias="lineManagerEmail")
    """Set the line manager by email address. Mutually exclusive with lineManager and lineManagerId."""

    line_manager_id: OptionalNullable[str] = Field(default=UNSET, alias="lineManagerId")
    """Set the line manager by SaaS Manager person ID. Mutually exclusive with lineManager and lineManagerEmail."""

    employee_type: OptionalNullable[str] = Field(default=UNSET, alias="employeeType")
    """A free-text employee type (e.g. full-time, part-time). Distinct from personType."""

    person_type: Optional[PersonTypeOrStr] = Field(default=UNSET, alias="personType")
    """Classifies the person: Employee, Contractor, ServiceAccount or External. Distinct from the free-text
    employeeType."""

    aliases: OptionalNullable[list[str]] = UNSET
    """Email addresses linked to this person"""

    user_name: OptionalNullable[str] = Field(default=UNSET, alias="userName")
    """The user's logon name (from integrations)"""

    first_name: OptionalNullable[str] = Field(default=UNSET, alias="firstName")
    """First name"""

    last_name: OptionalNullable[str] = Field(default=UNSET, alias="lastName")
    """Last name"""

    email: OptionalNullable[str] = UNSET
    """Primary email address"""

    job_title: OptionalNullable[str] = Field(default=UNSET, alias="jobTitle")
    """Job title"""

    location_id: OptionalNullable[str] = Field(default=UNSET, alias="locationId")
    """The location's unique identifier (derived from location)"""

    location: OptionalNullable[str] = UNSET
    """A description of the user's location. A matching location is found or created when set."""

    location_country_code: OptionalNullable[str] = Field(default=UNSET, alias="locationCountryCode")
    """The user's country (derived from location)"""

    location_timezone: OptionalNullable[str] = Field(default=UNSET, alias="locationTimezone")
    """The IANA time zone name of the user's location, e.g. ``America/New_York`` (derived from location)"""

    cost_center_id: OptionalNullable[str] = Field(default=UNSET, alias="costCenterId")
    """The ID of the cost center (derived from costCenter)"""

    cost_center: OptionalNullable[str] = Field(default=UNSET, alias="costCenter")
    """Cost center. A matching cost center is found or created when set."""

    organizational_unit: OptionalNullable[str] = Field(default=UNSET, alias="organizationalUnit")
    """The organizational unit, sourced from directory integrations (e.g. Google Workspace, Active Directory)."""

    login_name: OptionalNullable[str] = Field(default=UNSET, alias="loginName")
    """The person's login name on the local domain. Used in conjunction with the SaaS Manager Browser Extension Helper
    to determine the identity of the logged in user."""

    timezone: OptionalNullable[str] = UNSET
    """The person's IANA time zone name, e.g. ``America/New_York``"""

    employee_id: OptionalNullable[str] = Field(default=UNSET, alias="employeeId")
    """Employee ID"""

    phone_number: OptionalNullable[str] = Field(default=UNSET, alias="phoneNumber")
    """Phone number"""

    status: Optional[PersonStatusOrStr] = UNSET
    """Status (new, terminated, etc)"""

    personal_address: Optional[AddressDetails] = Field(default=UNSET, alias="personalAddress")
    """Home address"""

    line_manager: Optional[PersonInfo] = Field(default=UNSET, alias="lineManager")
    """The person's line manager. On input, set it by the line manager's id or email (other fields are ignored);
    alternatively use lineManagerId or lineManagerEmail. These three forms are mutually exclusive."""

    teams: OptionalNullable[list[Team]] = UNSET
    """The teams the person belongs to. When creating or replacing, supply teams by ID, or by name (a team is created if
    the name is not found); mutually exclusive with teamIds."""

    custom_fields: OptionalNullable[dict[str, PersonCustomFieldValue]] = Field(default=UNSET, alias="customFields")
    """Custom field values"""

    start_date: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="startDate")
    """(ISO format) Date that the person joined the organization. Passing null clears the date."""

    leaving_date: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="leavingDate")
    """(ISO format) Date that the person left the organization or is due to lave. Passing null clears the date."""

    created_by: Optional[UserInfo] = Field(default=UNSET, alias="createdBy")
    """The user that created the person record"""

    created_dtm: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="createdDtm")
    """The timestamp for when the person record was created"""

    last_modified_by: Optional[UserInfo] = Field(default=UNSET, alias="lastModifiedBy")
    """The user that last modified the person record"""

    last_modified_dtm: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDtm")
    """The timestamp for when the person record was last modified"""


class PersonPutDict(TypedDict):
    id: NotRequired[str | None]
    team_ids: NotRequired[list[str] | None]
    line_manager_email: NotRequired[str | None]
    line_manager_id: NotRequired[str | None]
    employee_type: NotRequired[str | None]
    person_type: NotRequired[PersonTypeOrStr]
    aliases: NotRequired[list[str] | None]
    user_name: NotRequired[str | None]
    first_name: NotRequired[str | None]
    last_name: NotRequired[str | None]
    email: NotRequired[str | None]
    job_title: NotRequired[str | None]
    location_id: NotRequired[str | None]
    location: NotRequired[str | None]
    location_country_code: NotRequired[str | None]
    location_timezone: NotRequired[str | None]
    cost_center_id: NotRequired[str | None]
    cost_center: NotRequired[str | None]
    organizational_unit: NotRequired[str | None]
    login_name: NotRequired[str | None]
    timezone: NotRequired[str | None]
    employee_id: NotRequired[str | None]
    phone_number: NotRequired[str | None]
    status: NotRequired[PersonStatusOrStr]
    personal_address: NotRequired[AddressDetailsDict]
    line_manager: NotRequired[PersonInfoDict]
    teams: NotRequired[list[TeamDict] | None]
    custom_fields: NotRequired[dict[str, PersonCustomFieldValueDict] | None]
    start_date: NotRequired[RFC3339DateTime | None]
    leaving_date: NotRequired[RFC3339DateTime | None]
    created_by: NotRequired[UserInfoDict]
    created_dtm: NotRequired[RFC3339DateTime | None]
    last_modified_by: NotRequired[UserInfoDict]
    last_modified_dtm: NotRequired[RFC3339DateTime | None]
