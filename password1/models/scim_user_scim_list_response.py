from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scim_user import ScimUser, ScimUserDict


class ScimUserScimListResponse(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    total_results: Optional[int] = Field(default=UNSET, alias="totalResults")
    """The total number of results matching the query, across all pages."""

    items_per_page: Optional[int] = Field(default=UNSET, alias="itemsPerPage")
    """The number of results returned in this page."""

    start_index: Optional[int] = Field(default=UNSET, alias="startIndex")
    """The 1-based index of the first result in this page."""

    schemas: Optional[list[str]] = UNSET
    """The SCIM schema URIs for this response. Always the SCIM ``ListResponse`` schema."""

    resources: Optional[list[ScimUser]] = Field(default=UNSET, alias="Resources")
    """The resources returned in this page."""


class ScimUserScimListResponseDict(TypedDict):
    total_results: NotRequired[int]
    items_per_page: NotRequired[int]
    start_index: NotRequired[int]
    schemas: NotRequired[list[str]]
    resources: NotRequired[list[ScimUserDict]]
