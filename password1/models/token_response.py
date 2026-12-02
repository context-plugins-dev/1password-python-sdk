from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TokenResponse(SdkBaseModel):
    access_token: Optional[str] = UNSET
    """The access token to send as a bearer token on API requests."""

    token_type: Optional[str] = UNSET
    """The token type; always ``Bearer``."""

    expires_in: Optional[int] = UNSET
    """The token lifetime in seconds (access tokens expire after ~60 minutes)."""

    scope: Optional[str] = UNSET
    """The space-separated scopes granted."""

    refresh_token: Optional[str] = UNSET
    """A refresh token (Authorization Code flow only, when ``offline_access`` was requested)."""


class TokenResponseDict(TypedDict):
    access_token: NotRequired[str]
    token_type: NotRequired[str]
    expires_in: NotRequired[int]
    scope: NotRequired[str]
    refresh_token: NotRequired[str]
