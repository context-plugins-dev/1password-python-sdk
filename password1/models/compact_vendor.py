from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CompactVendor(SdkBaseModel):
    """An app vendor"""

    model_config = ConfigDict(extra="forbid")

    id: Optional[str] = UNSET
    """The vendor's id"""

    name: Optional[str] = UNSET
    """The vendor's name"""


class CompactVendorDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
