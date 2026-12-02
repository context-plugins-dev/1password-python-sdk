from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class EventRequest(SdkBaseModel):
    """The request body for fetching events. Must include either a cursor string from a previous response to continue
    pagination, or a ResetCursor object to start fetching from a specific time."""

    limit: int = 100
    """The maximum number of event records to return per page."""

    cursor: Optional[str] = UNSET
    """A cursor from a previous response to continue fetching events from where the last request left off."""

    start_time: Optional[RFC3339DateTime] = UNSET
    """An ISO 8601 timestamp to begin fetching events from a specific time. Used to create a new cursor starting from
    this point."""


class EventRequestDict(TypedDict):
    limit: NotRequired[int]
    cursor: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
