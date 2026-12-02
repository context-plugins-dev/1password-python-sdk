from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .person_link_value import PersonLinkValue, PersonLinkValueDict
from .person_person_value import PersonPersonValue, PersonPersonValueDict


class PersonCustomFieldValue(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    number_value: OptionalNullable[float] = Field(default=UNSET, alias="numberValue")
    option_value: OptionalNullable[list[str]] = Field(default=UNSET, alias="optionValue")
    text_value: OptionalNullable[str] = Field(default=UNSET, alias="textValue")
    date_value: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="dateValue")
    link_value: Optional[PersonLinkValue] = Field(default=UNSET, alias="linkValue")
    person_value: Optional[PersonPersonValue] = Field(default=UNSET, alias="personValue")


class PersonCustomFieldValueDict(TypedDict):
    number_value: NotRequired[float | None]
    option_value: NotRequired[list[str] | None]
    text_value: NotRequired[str | None]
    date_value: NotRequired[RFC3339DateTime | None]
    link_value: NotRequired[PersonLinkValueDict]
    person_value: NotRequired[PersonPersonValueDict]
