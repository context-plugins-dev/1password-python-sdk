from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .scim_patch_op import ScimPatchOp, ScimPatchOpDict
from .scim_resource_type_metadata import ScimResourceTypeMetadata, ScimResourceTypeMetadataDict


class ScimPatch(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    schemas: Optional[list[str]] = UNSET
    operations: OptionalNullable[list[ScimPatchOp]] = Field(default=UNSET, alias="Operations")
    id: OptionalNullable[str] = UNSET
    """The service-provider-assigned SCIM resource ID. Server-controlled; ignored on requests."""

    external_id: OptionalNullable[str] = Field(default=UNSET, alias="externalId")
    """An identifier for the resource as defined by the provisioning client."""

    meta: Optional[ScimResourceTypeMetadata] = UNSET
    """Resource metadata (created/last-modified timestamps, resource type, location). Server-controlled; ignored on
    requests."""


class ScimPatchDict(TypedDict):
    schemas: NotRequired[list[str]]
    operations: NotRequired[list[ScimPatchOpDict] | None]
    id: NotRequired[str | None]
    external_id: NotRequired[str | None]
    meta: NotRequired[ScimResourceTypeMetadataDict]
