from __future__ import annotations

from uuid import UUID

from pydantic import EmailStr
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventUser(SdkBaseModel):
    """Represents a user involved in an event."""

    uuid: Optional[UUID] = UNSET
    """The unique identifier of the user."""

    name: Optional[str] = UNSET
    """The name of the user."""

    email: Optional[EmailStr] = UNSET
    """The email address of the user."""


class EventUserDict(TypedDict):
    uuid: NotRequired[UUID]
    name: NotRequired[str]
    email: NotRequired[EmailStr]
