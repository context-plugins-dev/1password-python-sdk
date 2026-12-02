from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AppLicensePaymentMethod(str, Enum):
    CREDIT_CARD = "CreditCard"
    INVOICE = "Invoice"

    __str__ = str.__str__


AppLicensePaymentMethodOrStr: TypeAlias = Annotated[
    AppLicensePaymentMethod | str, open_enum_validator(AppLicensePaymentMethod)
]
