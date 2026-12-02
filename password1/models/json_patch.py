from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.op import OpOrStr


class JsonPatch(SdkBaseModel):
    op: OpOrStr
    """The operation to perform."""

    path: str
    """A JSON Pointer to the target location in the item."""

    value: Optional[Any] = UNSET
    """The value to use in the operation. Required for add and replace."""


class JsonPatchDict(TypedDict):
    op: OpOrStr
    path: str
    value: NotRequired[Any]
