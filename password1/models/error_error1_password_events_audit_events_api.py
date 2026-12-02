from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ErrorError1PasswordEventsAuditEventsApi(SdkBaseModel):
    """Represents an error response from the Events API."""

    status: Optional[int] = UNSET
    """The HTTP status code."""

    message: Optional[str] = UNSET
    """A human-readable error message."""


class ErrorError1PasswordEventsAuditEventsApiDict(TypedDict):
    status: NotRequired[int]
    message: NotRequired[str]
