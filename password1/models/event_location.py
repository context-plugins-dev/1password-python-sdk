from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EventLocation(SdkBaseModel):
    """Geographic location information associated with an event."""

    country: Optional[str] = UNSET
    """The two-letter ISO country code."""

    region: Optional[str] = UNSET
    """The region or state."""

    city: Optional[str] = UNSET
    """The city name."""

    latitude: Optional[float] = UNSET
    """The latitude coordinate."""

    longitude: Optional[float] = UNSET
    """The longitude coordinate."""


class EventLocationDict(TypedDict):
    country: NotRequired[str]
    region: NotRequired[str]
    city: NotRequired[str]
    latitude: NotRequired[float]
    longitude: NotRequired[float]
