from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr
from .item import Item, ItemDict
from .vault import Vault, VaultDict


class Resource(SdkBaseModel):
    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="type")
    vault: Optional[Vault] = UNSET
    item: Optional[Item] = UNSET
    item_version: Optional[int] = Field(default=UNSET, alias="itemVersion")


class ResourceDict(TypedDict):
    type_: NotRequired[TypeOrStr]
    vault: NotRequired[VaultDict]
    item: NotRequired[ItemDict]
    item_version: NotRequired[int]
