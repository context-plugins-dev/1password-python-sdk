from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device_field_option import DeviceFieldOption, DeviceFieldOptionDict
from .enums.device_custom_field_type import DeviceCustomFieldTypeOrStr


class DeviceField(SdkBaseModel):
    """An asset custom field definition"""

    model_config = ConfigDict(extra="forbid")

    id: Optional[str] = UNSET
    """The custom field's unique ID"""

    provider_id: Optional[str] = Field(default=UNSET, alias="providerId")
    """The ID of the integration that provides the field, if any"""

    name: Optional[str] = UNSET
    """The custom field's display name"""

    lookup_key: Optional[str] = Field(default=UNSET, alias="lookupKey")
    """The lookup key used as the field's key in the customFields object"""

    type_: Optional[DeviceCustomFieldTypeOrStr] = Field(default=UNSET, alias="type")
    """The custom field's value type"""

    options: Optional[list[DeviceFieldOption]] = UNSET
    """For option-type fields, the available options"""


class DeviceFieldDict(TypedDict):
    id: NotRequired[str]
    provider_id: NotRequired[str]
    name: NotRequired[str]
    lookup_key: NotRequired[str]
    type_: NotRequired[DeviceCustomFieldTypeOrStr]
    options: NotRequired[list[DeviceFieldOptionDict]]
