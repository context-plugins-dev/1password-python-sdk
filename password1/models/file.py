from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .section_ref import SectionRef, SectionRefDict


class File(SdkBaseModel):
    """Represents a file attached to an item in a vault."""

    id: Optional[UUID] = UNSET
    """The unique identifier for the file."""

    name: Optional[str] = UNSET
    """The name of the file."""

    size: Optional[int] = UNSET
    """The size of the file in bytes."""

    content_path: Optional[str] = UNSET
    """The API path to retrieve the file content."""

    section: Optional[SectionRef] = UNSET
    """A reference to a section within an item."""

    content: Optional[str] = UNSET
    """The base64-encoded file content, included when inline_files is true."""


class FileDict(TypedDict):
    id: NotRequired[UUID]
    name: NotRequired[str]
    size: NotRequired[int]
    content_path: NotRequired[str]
    section: NotRequired[SectionRefDict]
    content: NotRequired[str]
