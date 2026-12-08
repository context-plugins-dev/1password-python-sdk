from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ErrorError1PasswordConnectActivityApi(SdkBaseModel):
    """Represents an error response from the Connect server."""

    status: Optional[int] = UNSET
    """The HTTP status code."""

    message: Optional[str] = UNSET
    """A human-readable error message."""


class ErrorError1PasswordConnectActivityApiDict(TypedDict):
    status: NotRequired[int]
    message: NotRequired[str]
