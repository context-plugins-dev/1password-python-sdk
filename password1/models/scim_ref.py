from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class ScimRef(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    value: OptionalNullable[str] = UNSET
    ref: OptionalNullable[str] = Field(default=UNSET, alias="$ref")
    display: OptionalNullable[str] = UNSET


class ScimRefDict(TypedDict):
    value: NotRequired[str | None]
    ref: NotRequired[str | None]
    display: NotRequired[str | None]
