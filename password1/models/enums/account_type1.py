from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AccountType1(str, Enum):
    """The 1Password account type. I for individual, F for family."""

    I_ = "I"
    F = "F"

    __str__ = str.__str__


AccountType1OrStr: TypeAlias = Annotated[AccountType1 | str, open_enum_validator(AccountType1)]
