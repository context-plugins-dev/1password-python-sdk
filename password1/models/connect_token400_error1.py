from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectToken400Error1(SdkBaseModel):
    error: Optional[str] = UNSET
    """The OAuth 2.0 error code."""

    error_description: Optional[str] = UNSET
    """A human-readable description of the error."""


class ConnectToken400Error1Dict(TypedDict):
    error: NotRequired[str]
    error_description: NotRequired[str]
