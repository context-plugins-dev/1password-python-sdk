from __future__ import annotations

from typing import Any
from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .event_location import EventLocation, EventLocationDict
from .event_user import EventUser, EventUserDict
from .session import Session, SessionDict


class AuditEvent(SdkBaseModel):
    """Represents an audit event recording an action performed by a team member within the 1Password account."""

    uuid: Optional[UUID] = UNSET
    """The unique identifier for the audit event."""

    timestamp: Optional[RFC3339DateTime] = UNSET
    """When the action was performed."""

    actor_uuid: Optional[UUID] = UNSET
    """The UUID of the user who performed the action."""

    actor_details: Optional[EventUser] = UNSET
    """Represents a user involved in an event."""

    action: Optional[str] = UNSET
    """The type of action that was performed."""

    object_type: Optional[str] = UNSET
    """The type of object the action was performed on."""

    object_uuid: Optional[UUID] = UNSET
    """The UUID of the object the action was performed on."""

    object_details: Optional[dict[str, Any]] = UNSET
    """Additional details about the object of the action."""

    aux_id: Optional[int] = UNSET
    """An auxiliary identifier providing additional context."""

    aux_uuid: Optional[UUID] = UNSET
    """An auxiliary UUID providing additional context."""

    aux_details: Optional[dict[str, Any]] = UNSET
    """Additional auxiliary details about the event."""

    aux_info: Optional[str] = UNSET
    """Additional auxiliary information about the event."""

    session: Optional[Session] = UNSET
    """Information about the session in which the action occurred."""

    location: Optional[EventLocation] = UNSET
    """Geographic location information associated with an event."""


class AuditEventDict(TypedDict):
    uuid: NotRequired[UUID]
    timestamp: NotRequired[RFC3339DateTime]
    actor_uuid: NotRequired[UUID]
    actor_details: NotRequired[EventUserDict]
    action: NotRequired[str]
    object_type: NotRequired[str]
    object_uuid: NotRequired[UUID]
    object_details: NotRequired[dict[str, Any]]
    aux_id: NotRequired[int]
    aux_uuid: NotRequired[UUID]
    aux_details: NotRequired[dict[str, Any]]
    aux_info: NotRequired[str]
    session: NotRequired[SessionDict]
    location: NotRequired[EventLocationDict]
