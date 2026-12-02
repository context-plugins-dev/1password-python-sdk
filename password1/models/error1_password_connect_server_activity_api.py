from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Error1PasswordConnectServerActivityApi(SdkBaseModel):
    """Represents an error response from the Connect server."""

    status: Optional[int] = UNSET
    """The HTTP status code."""

    message: Optional[str] = UNSET
    """A human-readable error message."""


class Error1PasswordConnectServerActivityApiDict(TypedDict):
    status: NotRequired[int]
    message: NotRequired[str]
