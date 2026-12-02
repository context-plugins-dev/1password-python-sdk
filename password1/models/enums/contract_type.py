from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ContractType(str, Enum):
    ORDER_FORM = "OrderForm"
    MSA = "MSA"
    GENERIC_CONTRACT = "GenericContract"
    PURCHASE_ORDER = "PurchaseOrder"
    SUBSCRIPTION = "Subscription"

    __str__ = str.__str__


ContractTypeOrStr: TypeAlias = Annotated[ContractType | str, open_enum_validator(ContractType)]
