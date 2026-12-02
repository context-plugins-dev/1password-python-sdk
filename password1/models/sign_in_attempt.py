from __future__ import annotations

from uuid import UUID

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.category1_password_events_sign_in_attempts_api import Category1PasswordEventsSignInAttemptsApiOrStr
from .enums.type1_password_events_sign_in_attempts_api import Type1PasswordEventsSignInAttemptsApiOrStr
from .event_client import EventClient, EventClientDict
from .event_user import EventUser, EventUserDict


class SignInAttempt(SdkBaseModel):
    """Represents a single sign-in attempt to a 1Password account."""

    uuid: Optional[UUID] = UNSET
    """The unique identifier for the sign-in attempt."""

    session_uuid: Optional[UUID] = UNSET
    """The UUID of the session associated with the sign-in attempt."""

    timestamp: Optional[RFC3339DateTime] = UNSET
    """When the sign-in attempt occurred."""

    category: Optional[Category1PasswordEventsSignInAttemptsApiOrStr] = UNSET
    """The category of the sign-in attempt."""

    type_: Optional[Type1PasswordEventsSignInAttemptsApiOrStr] = Field(default=UNSET, alias="type")
    """The type of sign-in method used."""

    country: Optional[str] = UNSET
    """The two-letter ISO country code of the sign-in location."""

    target_user: Optional[EventUser] = UNSET
    """Represents a user involved in an event."""

    client: Optional[EventClient] = UNSET
    """Information about the client application used in an event."""


class SignInAttemptDict(TypedDict):
    uuid: NotRequired[UUID]
    session_uuid: NotRequired[UUID]
    timestamp: NotRequired[RFC3339DateTime]
    category: NotRequired[Category1PasswordEventsSignInAttemptsApiOrStr]
    type_: NotRequired[Type1PasswordEventsSignInAttemptsApiOrStr]
    country: NotRequired[str]
    target_user: NotRequired[EventUserDict]
    client: NotRequired[EventClientDict]
