from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sign_in_attempt import SignInAttempt, SignInAttemptDict


class SignInAttemptResponse(SdkBaseModel):
    """The response containing sign-in attempt records and a cursor for pagination."""

    cursor: Optional[str] = UNSET
    """A cursor to use in the next request to continue fetching events."""

    has_more: Optional[bool] = UNSET
    """Whether there are more events available to fetch using the cursor."""

    items: Optional[list[SignInAttempt]] = UNSET
    """The list of sign-in attempt records."""


class SignInAttemptResponseDict(TypedDict):
    cursor: NotRequired[str]
    has_more: NotRequired[bool]
    items: NotRequired[list[SignInAttemptDict]]
