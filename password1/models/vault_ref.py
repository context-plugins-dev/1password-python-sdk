from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VaultRef(SdkBaseModel):
    """A reference to a vault."""

    id: Optional[UUID] = UNSET
    """The unique identifier of the referenced vault."""


class VaultRefDict(TypedDict):
    id: NotRequired[UUID]
