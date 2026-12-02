from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .person_app import PersonApp, PersonAppDict


class PersonAppPage(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    next: Optional[str] = UNSET
    """The URL of the next page of results. Absent when there are no more results."""

    results: Optional[list[PersonApp]] = UNSET
    """The page of results."""


class PersonAppPageDict(TypedDict):
    next: NotRequired[str]
    results: NotRequired[list[PersonAppDict]]
