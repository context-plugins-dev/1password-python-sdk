from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.action1_password_events_item_usages_api import Action1PasswordEventsItemUsagesApiOrStr
from .event_client import EventClient, EventClientDict
from .event_location import EventLocation, EventLocationDict
from .event_user import EventUser, EventUserDict


class ItemUsage(SdkBaseModel):
    """Represents a record of an item in a shared vault being accessed, modified, or used."""

    uuid: Optional[UUID] = UNSET
    """The unique identifier for the item usage record."""

    timestamp: Optional[RFC3339DateTime] = UNSET
    """When the item was accessed."""

    used_version: Optional[int] = UNSET
    """The version of the item that was used."""

    vault_uuid: Optional[UUID] = UNSET
    """The UUID of the vault containing the item."""

    item_uuid: Optional[UUID] = UNSET
    """The UUID of the item that was used."""

    action: Optional[Action1PasswordEventsItemUsagesApiOrStr] = UNSET
    """The type of action performed on the item."""

    user: Optional[EventUser] = UNSET
    """Represents a user involved in an event."""

    client: Optional[EventClient] = UNSET
    """Information about the client application used in an event."""

    location: Optional[EventLocation] = UNSET
    """Geographic location information associated with an event."""


class ItemUsageDict(TypedDict):
    uuid: NotRequired[UUID]
    timestamp: NotRequired[RFC3339DateTime]
    used_version: NotRequired[int]
    vault_uuid: NotRequired[UUID]
    item_uuid: NotRequired[UUID]
    action: NotRequired[Action1PasswordEventsItemUsagesApiOrStr]
    user: NotRequired[EventUserDict]
    client: NotRequired[EventClientDict]
    location: NotRequired[EventLocationDict]
