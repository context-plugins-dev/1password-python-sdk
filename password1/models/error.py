from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Error(SdkBaseModel):
    """Represents an error response from the Partnership API."""

    status: Optional[int] = UNSET
    """The HTTP status code."""

    message: Optional[str] = UNSET
    """A human-readable error message."""

    code: Optional[str] = UNSET
    """A machine-readable error code."""


class ErrorDict(TypedDict):
    status: NotRequired[int]
    message: NotRequired[str]
    code: NotRequired[str]
