from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeviceFieldOption(SdkBaseModel):
    """An option that an option-type custom field can take"""

    model_config = ConfigDict(extra="forbid")

    id: Optional[str] = UNSET
    """The option's ID, used as its value"""

    label: Optional[str] = UNSET
    """The option's display label"""


class DeviceFieldOptionDict(TypedDict):
    id: NotRequired[str]
    label: NotRequired[str]
