from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .scim_address import ScimAddress, ScimAddressDict
from .scim_email import ScimEmail, ScimEmailDict
from .scim_entitlement import ScimEntitlement, ScimEntitlementDict
from .scim_name import ScimName, ScimNameDict
from .scim_phone_number import ScimPhoneNumber, ScimPhoneNumberDict
from .scim_photo import ScimPhoto, ScimPhotoDict
from .scim_ref import ScimRef, ScimRefDict
from .scim_role import ScimRole, ScimRoleDict
from .scim_user_metadata import ScimUserMetadata, ScimUserMetadataDict
from .scimx509_certificate import Scimx509Certificate, Scimx509CertificateDict


class ScimUser(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    schemas: Optional[list[str]] = UNSET
    user_name: OptionalNullable[str] = Field(default=UNSET, alias="userName")
    """Unique identifier for the user, typically their email address. Required; must belong to a domain verified for
    your organization. Immutable once set."""

    name: Optional[ScimName] = UNSET
    """The components of the user's name."""

    display_name: OptionalNullable[str] = Field(default=UNSET, alias="displayName")
    """The user's display name (derived from their name on output). Server-controlled."""

    nick_name: OptionalNullable[str] = Field(default=UNSET, alias="nickName")
    """Accepted for SCIM compatibility but ignored (not stored or returned)."""

    profile_url: OptionalNullable[str] = Field(default=UNSET, alias="profileUrl")
    """Accepted for SCIM compatibility but ignored (not stored or returned)."""

    title: OptionalNullable[str] = UNSET
    """The user's job title, e.g. "Vice President"."""

    user_type: OptionalNullable[str] = Field(default=UNSET, alias="userType")
    """Accepted for SCIM compatibility but ignored (not stored or returned)."""

    preferred_language: OptionalNullable[str] = Field(default=UNSET, alias="preferredLanguage")
    """The user's preferred language; mirrors locale on output. Set locale instead."""

    locale: OptionalNullable[str] = UNSET
    """The user's default locale, e.g. "en-US", used for localizing currency, dates and numbers."""

    timezone: OptionalNullable[str] = UNSET
    """The user's time zone in IANA ("Olson") format, e.g. "America/Los_Angeles"."""

    active: Optional[bool] = UNSET
    """Whether the user is active. ``false`` suspends the user's SaaS Manager access."""

    password: OptionalNullable[str] = UNSET
    """A password for the user. Write-only; accepted for SCIM compatibility but never returned."""

    emails: OptionalNullable[list[ScimEmail]] = UNSET
    """Email addresses for the user."""

    phone_numbers: OptionalNullable[list[ScimPhoneNumber]] = Field(default=UNSET, alias="phoneNumbers")
    """Phone numbers for the user. Only the first value is stored."""

    photos: OptionalNullable[list[ScimPhoto]] = UNSET
    """Accepted for SCIM compatibility but ignored (not stored or returned)."""

    addresses: OptionalNullable[list[ScimAddress]] = UNSET
    """A physical mailing address. Accepted for SCIM compatibility but ignored (not stored or returned)."""

    groups: OptionalNullable[list[ScimRef]] = UNSET
    """Groups the user belongs to. Accepted for SCIM compatibility but ignored (not stored or returned)."""

    entitlements: OptionalNullable[list[ScimEntitlement]] = UNSET
    """Entitlements held by the user. Accepted for SCIM compatibility but ignored (not stored or returned)."""

    roles: OptionalNullable[list[ScimRole]] = UNSET
    """The SaaS Manager roles assigned to the user. Each role's ``value`` must match an existing role name."""

    x509_certificates: OptionalNullable[list[Scimx509Certificate]] = Field(default=UNSET, alias="x509Certificates")
    """Accepted for SCIM compatibility but ignored (not stored or returned)."""

    id: OptionalNullable[str] = UNSET
    """The service-provider-assigned SCIM resource ID. Server-controlled; ignored on requests."""

    external_id: OptionalNullable[str] = Field(default=UNSET, alias="externalId")
    """An identifier for the resource as defined by the provisioning client."""

    meta: Optional[ScimUserMetadata] = UNSET
    """Resource metadata (created/last-modified timestamps, resource type, location). Server-controlled; ignored on
    requests."""


class ScimUserDict(TypedDict):
    schemas: NotRequired[list[str]]
    user_name: NotRequired[str | None]
    name: NotRequired[ScimNameDict]
    display_name: NotRequired[str | None]
    nick_name: NotRequired[str | None]
    profile_url: NotRequired[str | None]
    title: NotRequired[str | None]
    user_type: NotRequired[str | None]
    preferred_language: NotRequired[str | None]
    locale: NotRequired[str | None]
    timezone: NotRequired[str | None]
    active: NotRequired[bool]
    password: NotRequired[str | None]
    emails: NotRequired[list[ScimEmailDict] | None]
    phone_numbers: NotRequired[list[ScimPhoneNumberDict] | None]
    photos: NotRequired[list[ScimPhotoDict] | None]
    addresses: NotRequired[list[ScimAddressDict] | None]
    groups: NotRequired[list[ScimRefDict] | None]
    entitlements: NotRequired[list[ScimEntitlementDict] | None]
    roles: NotRequired[list[ScimRoleDict] | None]
    x509_certificates: NotRequired[list[Scimx509CertificateDict] | None]
    id: NotRequired[str | None]
    external_id: NotRequired[str | None]
    meta: NotRequired[ScimUserMetadataDict]
