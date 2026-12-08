from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .section_file import SectionFile, SectionFileDict


class File1PasswordConnectItemsApi(SdkBaseModel):
    id: Optional[str] = UNSET
    """ID of the file"""

    name: Optional[str] = UNSET
    """Name of the file"""

    size: Optional[int] = UNSET
    """Size in bytes of the file"""

    content_path: Optional[str] = UNSET
    """Path of the Connect API that can be used to download the contents of this file."""

    section: Optional[SectionFile] = UNSET
    """For files that are in a section, this field describes the section."""

    content: Optional[str] = UNSET
    """Base64-encoded contents of the file. Only set if size <= OP_MAX_INLINE_FILE_SIZE_KB kb and ``inline_files`` is
    set to ``true``."""


class File1PasswordConnectItemsApiDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    size: NotRequired[int]
    content_path: NotRequired[str]
    section: NotRequired[SectionFileDict]
    content: NotRequired[str]
