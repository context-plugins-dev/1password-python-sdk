from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .log_event import LogEvent, LogEventDict


class LogEvents(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    next: Optional[str] = UNSET
    """A cursor URL for the next page of results. Unlike the rest of the SaaS Manager API (which returns no value once
    paging is complete), the audit log is an append-only stream: this URL always points at where to resume, so keep
    following it to receive new events as they are written. The same URL is also returned in the ``link`` response
    header with ``rel="next"``."""

    results: Optional[list[LogEvent]] = UNSET
    """The audit log events for this page, oldest first (or newest first when sortOrder is DESCENDING)."""


class LogEventsDict(TypedDict):
    next: NotRequired[str]
    results: NotRequired[list[LogEventDict]]
