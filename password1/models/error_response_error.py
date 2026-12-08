from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ErrorResponseError(SdkBaseModel):
    status: Optional[int] = UNSET
    """HTTP Status Code"""

    message: Optional[str] = UNSET
    """A message detailing the error"""


class ErrorResponseErrorDict(TypedDict):
    status: NotRequired[int]
    message: NotRequired[str]
