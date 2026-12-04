from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.account_type_account import AccountTypeAccountOrStr
from .enums.status import StatusOrStr


class Account(SdkBaseModel):
    """Represents a partner billing account for a 1Password customer."""

    account_uid: Optional[str] = UNSET
    """The unique identifier for the customer's billing account."""

    account_type: Optional[AccountTypeAccountOrStr] = UNSET
    """The 1Password account type. I for individual, F for family."""

    domain: Optional[str] = UNSET
    """The domain associated with the customer's 1Password account."""

    status: Optional[StatusOrStr] = UNSET
    """The current status of the partner billing account."""

    activation_token: Optional[str] = UNSET
    """The unique activation token used to link the customer's 1Password account with their partner billing account.
    Append this to a 1Password partnership redemption link."""

    ends_at: Optional[RFC3339DateTime] = UNSET
    """The date and time the customer's account is scheduled to be removed from the partner billing service."""

    created_at: Optional[RFC3339DateTime] = UNSET
    """The date and time the billing account was created."""


class AccountDict(TypedDict):
    account_uid: NotRequired[str]
    account_type: NotRequired[AccountTypeAccountOrStr]
    domain: NotRequired[str]
    status: NotRequired[StatusOrStr]
    activation_token: NotRequired[str]
    ends_at: NotRequired[RFC3339DateTime]
    created_at: NotRequired[RFC3339DateTime]
