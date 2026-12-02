from __future__ import annotations

from uuid import UUID

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.category import CategoryOrStr
from .enums.state import StateOrStr
from .url import Url, UrlDict
from .vault_ref import VaultRef, VaultRefDict


class Item1PasswordConnectServerItemsApi(SdkBaseModel):
    """Represents a summary of a 1Password item with basic metadata. Use the get item endpoint to retrieve full
    details."""

    id: Optional[UUID] = UNSET
    """The unique identifier for the item."""

    title: Optional[str] = UNSET
    """The title of the item."""

    vault: Optional[VaultRef] = UNSET
    """A reference to a vault."""

    category: Optional[CategoryOrStr] = UNSET
    """The category of the item."""

    urls: Optional[list[Url]] = UNSET
    """URLs associated with the item."""

    favorite: Optional[bool] = UNSET
    """Whether the item is marked as a favorite."""

    tags: Optional[list[str]] = UNSET
    """Tags applied to the item."""

    version: Optional[int] = UNSET
    """The version number of the item."""

    state: Optional[StateOrStr] = UNSET
    """The state of the item."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time the item was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time the item was last updated."""

    last_edited_by: Optional[UUID] = Field(default=UNSET, alias="lastEditedBy")
    """The UUID of the user who last edited the item."""


class Item1PasswordConnectServerItemsApiDict(TypedDict):
    id: NotRequired[UUID]
    title: NotRequired[str]
    vault: NotRequired[VaultRefDict]
    category: NotRequired[CategoryOrStr]
    urls: NotRequired[list[UrlDict]]
    favorite: NotRequired[bool]
    tags: NotRequired[list[str]]
    version: NotRequired[int]
    state: NotRequired[StateOrStr]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    last_edited_by: NotRequired[UUID]
