from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class UpdateAccountRequest(SdkBaseModel):
    """The request body for updating a partner billing account."""

    ends_at: Optional[RFC3339DateTime] = UNSET
    """The date and time to schedule removal of the customer's billing account from the partner billing service. ISO
    8601 format."""


class UpdateAccountRequestDict(TypedDict):
    ends_at: NotRequired[RFC3339DateTime]
