from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.op import OpOrStr


class Patch(SdkBaseModel):
    op: OpOrStr
    path: str
    """An RFC6901 JSON Pointer pointing to the Item document, an Item Attribute, and Item Field by Field ID, or an Item
    Field Attribute"""

    value: Optional[dict[str, Any]] = UNSET


class PatchDict(TypedDict):
    op: OpOrStr
    path: str
    value: NotRequired[dict[str, Any]]
