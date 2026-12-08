from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccountTypeCreateAccountRequest(str, Enum):
    """The 1Password account type for the customer. Individual (I) or Family (F). Team and business accounts are not
    supported."""

    I_ = "I"
    F = "F"

    __str__ = str.__str__


AccountTypeCreateAccountRequestOrStr: TypeAlias = Annotated[
    AccountTypeCreateAccountRequest | str, open_enum_validator(AccountTypeCreateAccountRequest)
]
