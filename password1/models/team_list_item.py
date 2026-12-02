from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class TeamListItem(SdkBaseModel):
    """A team together with its parent team ID"""

    model_config = ConfigDict(extra="forbid")

    parent_id: OptionalNullable[str] = Field(default=UNSET, alias="parentId")
    """The ID of the parent team, or null for a root team"""

    id: OptionalNullable[str] = UNSET
    """The team's unique ID. Omit when creating a team by name."""

    name: OptionalNullable[str] = UNSET
    """The team's name"""


class TeamListItemDict(TypedDict):
    parent_id: NotRequired[str | None]
    id: NotRequired[str | None]
    name: NotRequired[str | None]
