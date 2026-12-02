from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class ScimAddress(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    primary: Optional[bool] = UNSET
    type_: OptionalNullable[str] = Field(default=UNSET, alias="type")
    formatted: OptionalNullable[str] = UNSET
    street_address: OptionalNullable[str] = Field(default=UNSET, alias="streetAddress")
    locality: OptionalNullable[str] = UNSET
    region: OptionalNullable[str] = UNSET
    postal_code: OptionalNullable[str] = Field(default=UNSET, alias="postalCode")
    country: OptionalNullable[str] = UNSET


class ScimAddressDict(TypedDict):
    primary: NotRequired[bool]
    type_: NotRequired[str | None]
    formatted: NotRequired[str | None]
    street_address: NotRequired[str | None]
    locality: NotRequired[str | None]
    region: NotRequired[str | None]
    postal_code: NotRequired[str | None]
    country: NotRequired[str | None]
