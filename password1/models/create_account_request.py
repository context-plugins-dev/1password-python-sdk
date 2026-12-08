from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.account_type_create_account_request import AccountTypeCreateAccountRequestOrStr


class CreateAccountRequest(SdkBaseModel):
    """The request body for creating a new partner billing account."""

    account_uid: str
    """The unique identifier for the customer's billing account, supplied by the partner. Can be up to 200 characters
    with alphanumeric characters, hyphens, and periods."""

    account_type: AccountTypeCreateAccountRequestOrStr
    """The 1Password account type for the customer. Individual (I) or Family (F). Team and business accounts are not
    supported."""

    domain: str
    """The domain the customer can use for their new or existing 1Password account."""

    ends_at: Optional[RFC3339DateTime] = UNSET
    """The optional date and time to remove the customer's account from the partner billing service. ISO 8601 format."""


class CreateAccountRequestDict(TypedDict):
    account_uid: str
    account_type: AccountTypeCreateAccountRequestOrStr
    domain: str
    ends_at: NotRequired[RFC3339DateTime]
