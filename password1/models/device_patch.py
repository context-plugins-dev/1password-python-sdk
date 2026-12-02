from __future__ import annotations

from typing import Any

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .device_location import DeviceLocation, DeviceLocationDict
from .enums.device_platform import DevicePlatformOrStr
from .user_info import UserInfo, UserInfoDict


class DevicePatch(SdkBaseModel):
    """Selected device fields to update. Omitted fields are left unchanged; fields set to null are cleared."""

    model_config = ConfigDict(extra="forbid")

    status: OptionalNullable[str] = UNSET
    """The device's status, e.g. Deployed"""

    description: OptionalNullable[str] = UNSET
    """A description of the device"""

    assigned_to_email: OptionalNullable[str] = Field(default=UNSET, alias="assignedToEmail")
    """Assign the device to a person by email address. Pass null to unassign."""

    location_name: OptionalNullable[str] = Field(default=UNSET, alias="locationName")
    """Assign the device to a location by name (a location is found or created). Pass null to clear."""

    serial_number: OptionalNullable[str] = Field(default=UNSET, alias="serialNumber")
    """The serial number"""

    asset_tag: OptionalNullable[str] = Field(default=UNSET, alias="assetTag")
    """The asset tag"""

    purchase_date: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="purchaseDate")
    """(ISO format) The purchase date"""

    disposal_date: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="disposalDate")
    """(ISO format) The disposal date"""

    warranty_expiration_date: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="warrantyExpirationDate")
    """(ISO format) The warranty expiration date"""

    lifespan_expiration_date: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="lifespanExpirationDate")
    """(ISO format) The end of the device's useful life"""

    enrolled_dtm: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="enrolledDtm")
    """(ISO format) The date the device was enrolled"""

    net_price: OptionalNullable[float] = Field(default=UNSET, alias="netPrice")
    """The net price, in the currency given by netPriceCurrency"""

    net_price_currency: OptionalNullable[str] = Field(default=UNSET, alias="netPriceCurrency")
    """The ISO currency code for netPrice"""

    notes: OptionalNullable[str] = UNSET
    """Notes about the device"""

    is_encrypted: OptionalNullable[bool] = Field(default=UNSET, alias="isEncrypted")
    """Whether the device's storage is encrypted"""

    platform: Optional[DevicePlatformOrStr] = UNSET
    """The device's operating system platform"""

    os_version: OptionalNullable[str] = Field(default=UNSET, alias="osVersion")
    """The operating system version"""

    custom_fields: OptionalNullable[dict[str, Any]] = Field(default=UNSET, alias="customFields")
    """Custom field values to set, keyed by the field's lookup key"""

    device_name: OptionalNullable[str] = Field(default=UNSET, alias="deviceName")
    """The device name"""

    id: OptionalNullable[str] = UNSET
    """The device's SaaS Manager ID"""

    external_id: OptionalNullable[str] = Field(default=UNSET, alias="externalId")
    """The device's external ID, sourced from the integration that imported it."""

    hardware_vendor: OptionalNullable[str] = Field(default=UNSET, alias="hardwareVendor")
    """The hardware vendor (manufacturer)"""

    model_name: OptionalNullable[str] = Field(default=UNSET, alias="modelName")
    """The model name"""

    asset_type: OptionalNullable[str] = Field(default=UNSET, alias="assetType")
    """The asset type"""

    last_sync_dtm: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="lastSyncDtm")
    """The timestamp of the device's last sync from an integration."""

    created_by: Optional[UserInfo] = Field(default=UNSET, alias="createdBy")
    """The user that created the device record"""

    created_dtm: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="createdDtm")
    """The timestamp for when the device record was created"""

    last_modified_by: Optional[UserInfo] = Field(default=UNSET, alias="lastModifiedBy")
    """The user that last modified the device record"""

    last_modified_dtm: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDtm")
    """The timestamp for when the device record was last modified"""

    location: Optional[DeviceLocation] = UNSET
    """The device's location. To set the location, use locationName."""


class DevicePatchDict(TypedDict):
    status: NotRequired[str | None]
    description: NotRequired[str | None]
    assigned_to_email: NotRequired[str | None]
    location_name: NotRequired[str | None]
    serial_number: NotRequired[str | None]
    asset_tag: NotRequired[str | None]
    purchase_date: NotRequired[RFC3339DateTime | None]
    disposal_date: NotRequired[RFC3339DateTime | None]
    warranty_expiration_date: NotRequired[RFC3339DateTime | None]
    lifespan_expiration_date: NotRequired[RFC3339DateTime | None]
    enrolled_dtm: NotRequired[RFC3339DateTime | None]
    net_price: NotRequired[float | None]
    net_price_currency: NotRequired[str | None]
    notes: NotRequired[str | None]
    is_encrypted: NotRequired[bool | None]
    platform: NotRequired[DevicePlatformOrStr]
    os_version: NotRequired[str | None]
    custom_fields: NotRequired[dict[str, Any] | None]
    device_name: NotRequired[str | None]
    id: NotRequired[str | None]
    external_id: NotRequired[str | None]
    hardware_vendor: NotRequired[str | None]
    model_name: NotRequired[str | None]
    asset_type: NotRequired[str | None]
    last_sync_dtm: NotRequired[RFC3339DateTime | None]
    created_by: NotRequired[UserInfoDict]
    created_dtm: NotRequired[RFC3339DateTime | None]
    last_modified_by: NotRequired[UserInfoDict]
    last_modified_dtm: NotRequired[RFC3339DateTime | None]
    location: NotRequired[DeviceLocationDict]
