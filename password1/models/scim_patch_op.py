from __future__ import annotations

from typing import Any

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.op_saa_s_manager_scim_api import OpSaaSManagerScimApiOrStr


class ScimPatchOp(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    op: OptionalNullable[OpSaaSManagerScimApiOrStr] = UNSET
    """The patch operation."""

    path: OptionalNullable[str] = UNSET
    value: Optional[Any] = UNSET


class ScimPatchOpDict(TypedDict):
    op: NotRequired[OpSaaSManagerScimApiOrStr | None]
    path: NotRequired[str | None]
    value: NotRequired[Any]
