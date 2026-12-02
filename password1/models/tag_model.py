from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TagModel(SdkBaseModel):
    """A tag"""

    model_config = ConfigDict(extra="forbid")

    id: Optional[str] = UNSET
    """The tag id"""

    name: Optional[str] = UNSET
    """The tag"""

    name_intl: Optional[dict[str, str]] = Field(default=UNSET, alias="nameIntl")
    """International version of the tag"""


class TagModelDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    name_intl: NotRequired[dict[str, str]]
