from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Action(str, Enum):
    """The type of action performed on the item."""

    FILL = "fill"
    COPY = "copy"
    REVEAL = "reveal"
    SSO_FILL = "sso-fill"
    SECURE_COPY = "secure-copy"

    __str__ = str.__str__


ActionOrStr: TypeAlias = Annotated[Action | str, open_enum_validator(Action)]
