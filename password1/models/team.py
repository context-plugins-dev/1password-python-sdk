from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class Team(SdkBaseModel):
    """A team that a person can belong to"""

    model_config = ConfigDict(extra="forbid")

    id: OptionalNullable[str] = UNSET
    """The team's unique ID. Omit when creating a team by name."""

    name: OptionalNullable[str] = UNSET
    """The team's name"""


class TeamDict(TypedDict):
    id: NotRequired[str | None]
    name: NotRequired[str | None]
