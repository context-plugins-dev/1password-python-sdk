from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SectionRef(SdkBaseModel):
    """A reference to a section within an item."""

    id: Optional[str] = UNSET
    """The unique identifier of the referenced section."""


class SectionRefDict(TypedDict):
    id: NotRequired[str]
