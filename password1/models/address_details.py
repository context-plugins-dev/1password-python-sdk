from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class AddressDetails(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    street_address1: OptionalNullable[str] = Field(default=UNSET, alias="streetAddress1")
    street_address2: OptionalNullable[str] = Field(default=UNSET, alias="streetAddress2")
    city: OptionalNullable[str] = UNSET
    state_or_province: OptionalNullable[str] = Field(default=UNSET, alias="stateOrProvince")
    zip_or_postal_code: OptionalNullable[str] = Field(default=UNSET, alias="zipOrPostalCode")
    country_code: OptionalNullable[str] = Field(default=UNSET, alias="countryCode")


class AddressDetailsDict(TypedDict):
    street_address1: NotRequired[str | None]
    street_address2: NotRequired[str | None]
    city: NotRequired[str | None]
    state_or_province: NotRequired[str | None]
    zip_or_postal_code: NotRequired[str | None]
    country_code: NotRequired[str | None]
