from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Url(SdkBaseModel):
    """Represents a URL associated with an item."""

    primary: Optional[bool] = UNSET
    """Whether this is the primary URL for the item."""

    href: Optional[str] = UNSET
    """The URL value."""


class UrlDict(TypedDict):
    primary: NotRequired[bool]
    href: NotRequired[str]
