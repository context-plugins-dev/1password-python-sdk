from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class ScimEmail(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    primary: Optional[bool] = UNSET
    type_: OptionalNullable[str] = Field(default=UNSET, alias="type")
    display: OptionalNullable[str] = UNSET
    value: OptionalNullable[str] = UNSET


class ScimEmailDict(TypedDict):
    primary: NotRequired[bool]
    type_: NotRequired[str | None]
    display: NotRequired[str | None]
    value: NotRequired[str | None]
