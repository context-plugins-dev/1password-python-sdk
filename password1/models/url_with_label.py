from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UrlWithLabel(SdkBaseModel):
    label: Optional[str] = UNSET
    primary: Optional[bool] = UNSET
    href: str


class UrlWithLabelDict(TypedDict):
    label: NotRequired[str]
    primary: NotRequired[bool]
    href: str
