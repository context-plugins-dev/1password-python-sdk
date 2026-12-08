from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type1PasswordConnectItemsApi(str, Enum):
    STRING = "STRING"
    EMAIL = "EMAIL"
    CONCEALED = "CONCEALED"
    URL = "URL"
    TOTP = "TOTP"
    DATE = "DATE"
    MONTH_YEAR = "MONTH_YEAR"
    MENU = "MENU"

    __str__ = str.__str__


Type1PasswordConnectItemsApiOrStr: TypeAlias = Annotated[
    Type1PasswordConnectItemsApi | str, open_enum_validator(Type1PasswordConnectItemsApi)
]
