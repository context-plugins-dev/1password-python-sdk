from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class DeviceLocation(SdkBaseModel):
    """A real world location"""

    model_config = ConfigDict(extra="forbid")

    id: Optional[str] = UNSET
    """The location's unique ID"""

    name: OptionalNullable[str] = UNSET
    """The location's name"""

    country_code: OptionalNullable[str] = Field(default=UNSET, alias="countryCode")
    """The location's ISO country code"""


class DeviceLocationDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str | None]
    country_code: NotRequired[str | None]
