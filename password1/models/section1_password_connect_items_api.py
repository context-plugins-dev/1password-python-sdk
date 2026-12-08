from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Section1PasswordConnectItemsApi(SdkBaseModel):
    """Represents a section within an item used to organize fields into logical groups."""

    id: Optional[str] = UNSET
    """The unique identifier for the section."""

    label: Optional[str] = UNSET
    """The human-readable label for the section."""


class Section1PasswordConnectItemsApiDict(TypedDict):
    id: NotRequired[str]
    label: NotRequired[str]
