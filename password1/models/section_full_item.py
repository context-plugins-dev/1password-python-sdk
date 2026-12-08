from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SectionFullItem(SdkBaseModel):
    id: Optional[str] = UNSET
    label: Optional[str] = UNSET


class SectionFullItemDict(TypedDict):
    id: NotRequired[str]
    label: NotRequired[str]
