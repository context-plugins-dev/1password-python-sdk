from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel


class ScimRole(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    value: OptionalNullable[str] = UNSET
    """The role's value: the name of an existing SaaS Manager role."""

    display: OptionalNullable[str] = UNSET
    """A human-readable name for the role, for display purposes."""

    type_: OptionalNullable[str] = Field(default=UNSET, alias="type")
    """Accepted for SCIM compatibility but ignored (not stored or returned)."""

    primary: Optional[bool] = UNSET
    """Whether this is the primary role. The primary value ``true`` must appear at most once."""


class ScimRoleDict(TypedDict):
    value: NotRequired[str | None]
    display: NotRequired[str | None]
    type_: NotRequired[str | None]
    primary: NotRequired[bool]
