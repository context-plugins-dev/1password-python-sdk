from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scim_resource_type_metadata import ScimResourceTypeMetadata, ScimResourceTypeMetadataDict


class ScimResourceType(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    schemas: Optional[list[str]] = UNSET
    name: Optional[str] = UNSET
    endpoint: Optional[str] = UNSET
    description: Optional[str] = UNSET
    schema_value: Optional[str] = Field(default=UNSET, alias="schema")
    schema_extensions: Optional[str] = Field(default=UNSET, alias="schemaExtensions")
    id: Optional[str] = UNSET
    """The service-provider-assigned SCIM resource ID. Server-controlled; ignored on requests."""

    external_id: Optional[str] = Field(default=UNSET, alias="externalId")
    """An identifier for the resource as defined by the provisioning client."""

    meta: Optional[ScimResourceTypeMetadata] = UNSET
    """Resource metadata (created/last-modified timestamps, resource type, location). Server-controlled; ignored on
    requests."""


class ScimResourceTypeDict(TypedDict):
    schemas: NotRequired[list[str]]
    name: NotRequired[str]
    endpoint: NotRequired[str]
    description: NotRequired[str]
    schema_value: NotRequired[str]
    schema_extensions: NotRequired[str]
    id: NotRequired[str]
    external_id: NotRequired[str]
    meta: NotRequired[ScimResourceTypeMetadataDict]
