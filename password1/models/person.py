from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .address_details import AddressDetails, AddressDetailsDict
from .enums.person_status import PersonStatusOrStr
from .enums.person_type import PersonTypeOrStr
from .person_custom_field_value import PersonCustomFieldValue, PersonCustomFieldValueDict
from .person_info import PersonInfo, PersonInfoDict
from .team import Team, TeamDict
from .user_info import UserInfo, UserInfoDict


class Person(SdkBaseModel):
    """A SaaS Manager person"""

    model_config = ConfigDict(extra="forbid")

    id: Optional[str] = UNSET
    """The person's unique ID"""

    employee_type: Optional[str] = Field(default=UNSET, alias="employeeType")
    """A free-text employee type (e.g. full-time, part-time). Distinct from personType."""

    person_type: Optional[PersonTypeOrStr] = Field(default=UNSET, alias="personType")
    """Classifies the person: Employee, Contractor, ServiceAccount or External. Distinct from the free-text
    employeeType."""

    aliases: Optional[list[str]] = UNSET
    """Email addresses linked to this person"""

    user_name: Optional[str] = Field(default=UNSET, alias="userName")
    """The user's logon name (from integrations)"""

    first_name: Optional[str] = Field(default=UNSET, alias="firstName")
    """First name"""

    last_name: Optional[str] = Field(default=UNSET, alias="lastName")
    """Last name"""

    email: Optional[str] = UNSET
    """Primary email address"""

    job_title: Optional[str] = Field(default=UNSET, alias="jobTitle")
    """Job title"""

    location_id: Optional[str] = Field(default=UNSET, alias="locationId")
    """The location's unique identifier (derived from location)"""

    location: Optional[str] = UNSET
    """A description of the user's location. A matching location is found or created when set."""

    location_country_code: Optional[str] = Field(default=UNSET, alias="locationCountryCode")
    """The user's country (derived from location)"""

    location_timezone: Optional[str] = Field(default=UNSET, alias="locationTimezone")
    """The IANA time zone name of the user's location, e.g. ``America/New_York`` (derived from location)"""

    cost_center_id: Optional[str] = Field(default=UNSET, alias="costCenterId")
    """The ID of the cost center (derived from costCenter)"""

    cost_center: Optional[str] = Field(default=UNSET, alias="costCenter")
    """Cost center. A matching cost center is found or created when set."""

    organizational_unit: Optional[str] = Field(default=UNSET, alias="organizationalUnit")
    """The organizational unit, sourced from directory integrations (e.g. Google Workspace, Active Directory)."""

    login_name: Optional[str] = Field(default=UNSET, alias="loginName")
    """The person's login name on the local domain. Used in conjunction with the SaaS Manager Browser Extension Helper
    to determine the identity of the logged in user."""

    timezone: Optional[str] = UNSET
    """The person's IANA time zone name, e.g. ``America/New_York``"""

    employee_id: Optional[str] = Field(default=UNSET, alias="employeeId")
    """Employee ID"""

    phone_number: Optional[str] = Field(default=UNSET, alias="phoneNumber")
    """Phone number"""

    status: Optional[PersonStatusOrStr] = UNSET
    """Status (new, terminated, etc)"""

    personal_address: Optional[AddressDetails] = Field(default=UNSET, alias="personalAddress")
    """Home address"""

    line_manager: Optional[PersonInfo] = Field(default=UNSET, alias="lineManager")
    """The person's line manager. On input, set it by the line manager's id or email (other fields are ignored);
    alternatively use lineManagerId or lineManagerEmail. These three forms are mutually exclusive."""

    teams: Optional[list[Team]] = UNSET
    """The teams the person belongs to. When creating or replacing, supply teams by ID, or by name (a team is created if
    the name is not found); mutually exclusive with teamIds."""

    custom_fields: Optional[dict[str, PersonCustomFieldValue]] = Field(default=UNSET, alias="customFields")
    """Custom field values"""

    start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startDate")
    """(ISO format) Date that the person joined the organization. Passing null clears the date."""

    leaving_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="leavingDate")
    """(ISO format) Date that the person left the organization or is due to lave. Passing null clears the date."""

    created_by: Optional[UserInfo] = Field(default=UNSET, alias="createdBy")
    """The user that created the person record"""

    created_dtm: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdDtm")
    """The timestamp for when the person record was created"""

    last_modified_by: Optional[UserInfo] = Field(default=UNSET, alias="lastModifiedBy")
    """The user that last modified the person record"""

    last_modified_dtm: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDtm")
    """The timestamp for when the person record was last modified"""


class PersonDict(TypedDict):
    id: NotRequired[str]
    employee_type: NotRequired[str]
    person_type: NotRequired[PersonTypeOrStr]
    aliases: NotRequired[list[str]]
    user_name: NotRequired[str]
    first_name: NotRequired[str]
    last_name: NotRequired[str]
    email: NotRequired[str]
    job_title: NotRequired[str]
    location_id: NotRequired[str]
    location: NotRequired[str]
    location_country_code: NotRequired[str]
    location_timezone: NotRequired[str]
    cost_center_id: NotRequired[str]
    cost_center: NotRequired[str]
    organizational_unit: NotRequired[str]
    login_name: NotRequired[str]
    timezone: NotRequired[str]
    employee_id: NotRequired[str]
    phone_number: NotRequired[str]
    status: NotRequired[PersonStatusOrStr]
    personal_address: NotRequired[AddressDetailsDict]
    line_manager: NotRequired[PersonInfoDict]
    teams: NotRequired[list[TeamDict]]
    custom_fields: NotRequired[dict[str, PersonCustomFieldValueDict]]
    start_date: NotRequired[RFC3339DateTime]
    leaving_date: NotRequired[RFC3339DateTime]
    created_by: NotRequired[UserInfoDict]
    created_dtm: NotRequired[RFC3339DateTime]
    last_modified_by: NotRequired[UserInfoDict]
    last_modified_dtm: NotRequired[RFC3339DateTime]
