from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class ScimName(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    formatted: OptionalNullable[str] = UNSET
    """The full name formatted for display, e.g. "Ms. Barbara Jane Jensen, III"."""

    family_name: OptionalNullable[str] = Field(default=UNSET, alias="familyName")
    """The family (last) name of the user."""

    given_name: OptionalNullable[str] = Field(default=UNSET, alias="givenName")
    """The given (first) name of the user."""

    middle_name: OptionalNullable[str] = Field(default=UNSET, alias="middleName")
    """The middle name(s) of the user. Combined with the given name when stored."""

    honorific_prefix: OptionalNullable[str] = Field(default=UNSET, alias="honorificPrefix")
    honorific_suffix: OptionalNullable[str] = Field(default=UNSET, alias="honorificSuffix")


class ScimNameDict(TypedDict):
    formatted: NotRequired[str | None]
    family_name: NotRequired[str | None]
    given_name: NotRequired[str | None]
    middle_name: NotRequired[str | None]
    honorific_prefix: NotRequired[str | None]
    honorific_suffix: NotRequired[str | None]
