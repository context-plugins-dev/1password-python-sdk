from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .person import Person, PersonDict


class PersonPage(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    next: Optional[str] = UNSET
    """The URL of the next page of results. Absent when there are no more results."""

    results: Optional[list[Person]] = UNSET
    """The page of results."""


class PersonPageDict(TypedDict):
    next: NotRequired[str]
    results: NotRequired[list[PersonDict]]
