from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.op_json_patch import OpJsonPatchOrStr


class JsonPatch(SdkBaseModel):
    op: OpJsonPatchOrStr
    """The operation to perform."""

    path: str
    """A JSON Pointer to the target location in the item."""

    value: Optional[Any] = UNSET
    """The value to use in the operation. Required for add and replace."""


class JsonPatchDict(TypedDict):
    op: OpJsonPatchOrStr
    path: str
    value: NotRequired[Any]
