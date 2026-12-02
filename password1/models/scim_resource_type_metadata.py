from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel


class ScimResourceTypeMetadata(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    created: OptionalNullable[RFC3339DateTime] = UNSET
    last_modified: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="lastModified")
    version: OptionalNullable[str] = UNSET
    location: OptionalNullable[str] = UNSET
    resource_type: OptionalNullable[str] = Field(default=UNSET, alias="resourceType")


class ScimResourceTypeMetadataDict(TypedDict):
    created: NotRequired[RFC3339DateTime | None]
    last_modified: NotRequired[RFC3339DateTime | None]
    version: NotRequired[str | None]
    location: NotRequired[str | None]
    resource_type: NotRequired[str | None]
