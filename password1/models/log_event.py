from __future__ import annotations

from typing import Any

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .log_event_actor import LogEventActor, LogEventActorDict
from .log_event_client import LogEventClient, LogEventClientDict
from .log_event_target import LogEventTarget, LogEventTargetDict


class LogEvent(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: Optional[int] = UNSET
    """The SaaS Manager ID for the event."""

    published: Optional[RFC3339DateTime] = UNSET
    """The date and time the event occurred."""

    event_type: Optional[str] = Field(default=UNSET, alias="eventType")
    """The event type, e.g. "employee_login_success". See the list of event types in the documentation."""

    actor: Optional[LogEventActor] = UNSET
    """The user who performed the action."""

    client: Optional[LogEventClient] = UNSET
    """The client the action originated from. Omitted for SaaS Manager system events."""

    target: Optional[list[LogEventTarget]] = UNSET
    """The objects the action was performed on. Not all events have targets."""

    details: Optional[Any] = UNSET
    """Detailed information about the event. The shape varies by event type, e.g. field-value changes or counts of
    objects updated by an integration."""


class LogEventDict(TypedDict):
    id: NotRequired[int]
    published: NotRequired[RFC3339DateTime]
    event_type: NotRequired[str]
    actor: NotRequired[LogEventActorDict]
    client: NotRequired[LogEventClientDict]
    target: NotRequired[list[LogEventTargetDict]]
    details: NotRequired[Any]
