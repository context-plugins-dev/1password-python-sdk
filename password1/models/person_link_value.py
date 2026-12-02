from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class PersonLinkValue(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    href: OptionalNullable[str] = UNSET
    description: OptionalNullable[str] = UNSET


class PersonLinkValueDict(TypedDict):
    href: NotRequired[str | None]
    description: NotRequired[str | None]
