from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class Scimx509Certificate(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    value: OptionalNullable[str] = UNSET
    display: OptionalNullable[str] = UNSET
    type_: OptionalNullable[str] = Field(default=UNSET, alias="type")
    primary: Optional[bool] = UNSET


class Scimx509CertificateDict(TypedDict):
    value: NotRequired[str | None]
    display: NotRequired[str | None]
    type_: NotRequired[str | None]
    primary: NotRequired[bool]
