from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Item(SdkBaseModel):
    id: Optional[UUID] = UNSET
    """The unique identifier of the item."""


class ItemDict(TypedDict):
    id: NotRequired[UUID]
