from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SectionFile(SdkBaseModel):
    """For files that are in a section, this field describes the section."""

    id: Optional[str] = UNSET


class SectionFileDict(TypedDict):
    id: NotRequired[str]
