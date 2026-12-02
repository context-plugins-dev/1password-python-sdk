from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .app_field_option import AppFieldOption, AppFieldOptionDict
from .enums.customer_app_field_type import CustomerAppFieldTypeOrStr


class AppField(SdkBaseModel):
    """An application custom field definition"""

    model_config = ConfigDict(extra="forbid")

    id: Optional[str] = UNSET
    """The custom field's unique ID"""

    name: Optional[str] = UNSET
    """The custom field's display name"""

    lookup_key: Optional[str] = Field(default=UNSET, alias="lookupKey")
    """The lookup key used as the field's key in the customFields object"""

    type_: Optional[CustomerAppFieldTypeOrStr] = Field(default=UNSET, alias="type")
    """The custom field's value type"""

    options: Optional[list[AppFieldOption]] = UNSET
    """For option-type fields, the available options"""

    show_in_app_hub: Optional[bool] = Field(default=UNSET, alias="showInAppHub")
    """Whether the field is shown in the App Hub"""

    show_in_reporting: Optional[bool] = Field(default=UNSET, alias="showInReporting")
    """Whether the field is available in reporting"""


class AppFieldDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    lookup_key: NotRequired[str]
    type_: NotRequired[CustomerAppFieldTypeOrStr]
    options: NotRequired[list[AppFieldOptionDict]]
    show_in_app_hub: NotRequired[bool]
    show_in_reporting: NotRequired[bool]
