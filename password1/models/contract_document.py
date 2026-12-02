from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class ContractDocument(SdkBaseModel):
    """A document linked to a contract"""

    model_config = ConfigDict(extra="forbid")

    link_url: OptionalNullable[str] = Field(default=UNSET, alias="linkUrl")
    """A URL linking to the document"""

    description: OptionalNullable[str] = UNSET
    """A description of the document"""


class ContractDocumentDict(TypedDict):
    link_url: NotRequired[str | None]
    description: NotRequired[str | None]
