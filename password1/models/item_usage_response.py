from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .item_usage import ItemUsage, ItemUsageDict


class ItemUsageResponse(SdkBaseModel):
    """The response containing item usage records and a cursor for pagination."""

    cursor: Optional[str] = UNSET
    """A cursor to use in the next request to continue fetching events."""

    has_more: Optional[bool] = UNSET
    """Whether there are more events available to fetch using the cursor."""

    items: Optional[list[ItemUsage]] = UNSET
    """The list of item usage records."""


class ItemUsageResponseDict(TypedDict):
    cursor: NotRequired[str]
    has_more: NotRequired[bool]
    items: NotRequired[list[ItemUsageDict]]
