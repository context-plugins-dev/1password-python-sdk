from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.person_value_type import PersonValueTypeOrStr


class PersonInfoFlow(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: Optional[str] = UNSET
    person_type: Optional[PersonValueTypeOrStr] = Field(default=UNSET, alias="personType")
    name: Optional[str] = UNSET
    email: Optional[str] = UNSET


class PersonInfoFlowDict(TypedDict):
    id: NotRequired[str]
    person_type: NotRequired[PersonValueTypeOrStr]
    name: NotRequired[str]
    email: NotRequired[str]
