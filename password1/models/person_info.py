from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.person_value_type import PersonValueTypeOrStr


class PersonInfo(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: OptionalNullable[str] = UNSET
    person_type: Optional[PersonValueTypeOrStr] = Field(default=UNSET, alias="personType")
    name: OptionalNullable[str] = UNSET
    email: OptionalNullable[str] = UNSET


class PersonInfoDict(TypedDict):
    id: NotRequired[str | None]
    person_type: NotRequired[PersonValueTypeOrStr]
    name: NotRequired[str | None]
    email: NotRequired[str | None]
