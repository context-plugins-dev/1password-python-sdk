from __future__ import annotations

from typing import Any

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .device_assignee import DeviceAssignee, DeviceAssigneeDict
from .device_location import DeviceLocation, DeviceLocationDict
from .enums.device_platform import DevicePlatformOrStr
from .enums.status_type import StatusTypeOrStr
from .user_info import UserInfo, UserInfoDict


class Device(SdkBaseModel):
    """An asset (device)"""

    model_config = ConfigDict(extra="forbid")

    id: OptionalNullable[str] = UNSET
    """The asset's SaaS Manager ID. Supply to replace an existing asset."""

    external_id: OptionalNullable[str] = Field(default=UNSET, alias="externalId")
    """The asset's external ID, sourced from the integration that imported it."""

    status: OptionalNullable[str] = UNSET
    """The device's status. This is the status's reference ID; custom statuses are prefixed ``user_``. Defaults to New
    on creation."""

    status_type: OptionalNullable[StatusTypeOrStr] = Field(default=UNSET, alias="statusType")
    """The base status the device's status maps to. Custom statuses always map to one of these."""

    hardware_vendor: OptionalNullable[str] = Field(default=UNSET, alias="hardwareVendor")
    """The hardware vendor (manufacturer). Required when creating an asset."""

    model_name: OptionalNullable[str] = Field(default=UNSET, alias="modelName")
    """The model name. Required when creating an asset."""

    asset_type: OptionalNullable[str] = Field(default=UNSET, alias="assetType")
    """The asset type, e.g. Laptop"""

    serial_number: OptionalNullable[str] = Field(default=UNSET, alias="serialNumber")
    """The serial number"""

    description: OptionalNullable[str] = UNSET
    """A description of the asset, sourced from integrations."""

    device_name: OptionalNullable[str] = Field(default=UNSET, alias="deviceName")
    """The device name, sourced from integrations."""

    asset_tag: OptionalNullable[str] = Field(default=UNSET, alias="assetTag")
    """The asset tag"""

    purchased_date: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="purchasedDate")
    """(ISO format) The purchase date"""

    disposal_date: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="disposalDate")
    """(ISO format) The disposal date"""

    warranty_expiration_date: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="warrantyExpirationDate")
    """(ISO format) The warranty expiration date"""

    lifespan_expiration_date: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="lifespanExpirationDate")
    """(ISO format) The end of the asset's useful life"""

    notes: OptionalNullable[str] = UNSET
    """Notes about the asset"""

    assigned_to: Optional[DeviceAssignee] = Field(default=UNSET, alias="assignedTo")
    """The person the asset is assigned to. To set the assignee, use assignedToEmail."""

    assigned_to_email: OptionalNullable[str] = Field(default=UNSET, alias="assignedToEmail")
    """Assign the asset to a person by email address. Pass null to unassign."""

    net_price: OptionalNullable[float] = Field(default=UNSET, alias="netPrice")
    """The net price, in the currency given by netPriceCurrency"""

    net_price_currency: OptionalNullable[str] = Field(default=UNSET, alias="netPriceCurrency")
    """The ISO currency code for netPrice. Defaults to your base currency."""

    enrolled_dtm: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="enrolledDtm")
    """(ISO format) The date the asset was enrolled"""

    last_sync_dtm: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="lastSyncDtm")
    """The timestamp of the asset's last sync from an integration."""

    platform: Optional[DevicePlatformOrStr] = UNSET
    """The asset's operating system platform"""

    os_version: OptionalNullable[str] = Field(default=UNSET, alias="osVersion")
    """The operating system version"""

    is_encrypted: OptionalNullable[bool] = Field(default=UNSET, alias="isEncrypted")
    """Whether the asset's storage is encrypted"""

    custom_fields: OptionalNullable[dict[str, Any]] = Field(default=UNSET, alias="customFields")
    """Custom field values, keyed by the field's lookup key. Each value is the field's value directly: a string
    (text/single-select), a number, an ISO-8601 date, an array of strings (multi-select), or a link object ({ href,
    description })."""

    created_by: Optional[UserInfo] = Field(default=UNSET, alias="createdBy")
    """The user that created the asset record"""

    created_dtm: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="createdDtm")
    """The timestamp for when the asset record was created"""

    last_modified_by: Optional[UserInfo] = Field(default=UNSET, alias="lastModifiedBy")
    """The user that last modified the asset record"""

    last_modified_dtm: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDtm")
    """The timestamp for when the asset record was last modified"""

    location: Optional[DeviceLocation] = UNSET
    """The asset's location. To set the location, use locationName."""

    location_name: OptionalNullable[str] = Field(default=UNSET, alias="locationName")
    """Assign the asset to a location by name (a location is found or created). Pass null to clear."""


class DeviceDict(TypedDict):
    id: NotRequired[str | None]
    external_id: NotRequired[str | None]
    status: NotRequired[str | None]
    status_type: NotRequired[StatusTypeOrStr | None]
    hardware_vendor: NotRequired[str | None]
    model_name: NotRequired[str | None]
    asset_type: NotRequired[str | None]
    serial_number: NotRequired[str | None]
    description: NotRequired[str | None]
    device_name: NotRequired[str | None]
    asset_tag: NotRequired[str | None]
    purchased_date: NotRequired[RFC3339DateTime | None]
    disposal_date: NotRequired[RFC3339DateTime | None]
    warranty_expiration_date: NotRequired[RFC3339DateTime | None]
    lifespan_expiration_date: NotRequired[RFC3339DateTime | None]
    notes: NotRequired[str | None]
    assigned_to: NotRequired[DeviceAssigneeDict]
    assigned_to_email: NotRequired[str | None]
    net_price: NotRequired[float | None]
    net_price_currency: NotRequired[str | None]
    enrolled_dtm: NotRequired[RFC3339DateTime | None]
    last_sync_dtm: NotRequired[RFC3339DateTime | None]
    platform: NotRequired[DevicePlatformOrStr]
    os_version: NotRequired[str | None]
    is_encrypted: NotRequired[bool | None]
    custom_fields: NotRequired[dict[str, Any] | None]
    created_by: NotRequired[UserInfoDict]
    created_dtm: NotRequired[RFC3339DateTime | None]
    last_modified_by: NotRequired[UserInfoDict]
    last_modified_dtm: NotRequired[RFC3339DateTime | None]
    location: NotRequired[DeviceLocationDict]
    location_name: NotRequired[str | None]
