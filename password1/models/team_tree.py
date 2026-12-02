from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TeamTree(SdkBaseModel):
    """A team and its child teams, nested as a tree"""

    model_config = ConfigDict(extra="forbid")

    children: Optional[list[TeamTree]] = UNSET
    """The team's immediate child teams"""

    id: Optional[str] = UNSET
    """The team's unique ID. Omit when creating a team by name."""

    name: Optional[str] = UNSET
    """The team's name"""


class TeamTreeDict(TypedDict):
    children: NotRequired[list[TeamTreeDict]]
    id: NotRequired[str]
    name: NotRequired[str]
