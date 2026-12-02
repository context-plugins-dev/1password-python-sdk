from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class ScimPhoto(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    type_: OptionalNullable[str] = Field(default=UNSET, alias="type")
    value: OptionalNullable[str] = UNSET


class ScimPhotoDict(TypedDict):
    type_: NotRequired[str | None]
    value: NotRequired[str | None]
