from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .item import Item, ItemDict
from .vault_ref import VaultRef, VaultRefDict


class Resource(SdkBaseModel):
    """The resource that was accessed."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of resource."""

    vault: Optional[VaultRef] = UNSET
    """A reference to a vault."""

    item: Optional[Item] = UNSET
    item_version: Optional[int] = Field(default=UNSET, alias="itemVersion")
    """The version of the item."""


class ResourceDict(TypedDict):
    type_: NotRequired[str]
    vault: NotRequired[VaultRefDict]
    item: NotRequired[ItemDict]
    item_version: NotRequired[int]
