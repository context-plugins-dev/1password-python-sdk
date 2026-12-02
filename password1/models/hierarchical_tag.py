from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HierarchicalTag(SdkBaseModel):
    """A hierarchical tag with its children"""

    model_config = ConfigDict(extra="forbid")

    children: Optional[list[HierarchicalTag]] = UNSET
    id: Optional[str] = UNSET
    """The tag id"""

    name: Optional[str] = UNSET
    """The tag"""

    name_intl: Optional[dict[str, str]] = Field(default=UNSET, alias="nameIntl")
    """International version of the tag"""


class HierarchicalTagDict(TypedDict):
    children: NotRequired[list[HierarchicalTagDict]]
    id: NotRequired[str]
    name: NotRequired[str]
    name_intl: NotRequired[dict[str, str]]
