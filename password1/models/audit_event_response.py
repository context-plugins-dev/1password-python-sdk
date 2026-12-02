from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audit_event import AuditEvent, AuditEventDict


class AuditEventResponse(SdkBaseModel):
    """The response containing audit event records and a cursor for pagination."""

    cursor: Optional[str] = UNSET
    """A cursor to use in the next request to continue fetching events."""

    has_more: Optional[bool] = UNSET
    """Whether there are more events available to fetch using the cursor."""

    items: Optional[list[AuditEvent]] = UNSET
    """The list of audit event records."""


class AuditEventResponseDict(TypedDict):
    cursor: NotRequired[str]
    has_more: NotRequired[bool]
    items: NotRequired[list[AuditEventDict]]
