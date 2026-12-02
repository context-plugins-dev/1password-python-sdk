from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, RFC3339DateTime, SdkBaseModel


class ContractLineItem(SdkBaseModel):
    """A line item on a contract"""

    model_config = ConfigDict(extra="forbid")

    external_id: OptionalNullable[str] = Field(default=UNSET, alias="externalId")
    """Your own external ID for the line item. Either all line items have one, or none do."""

    description: OptionalNullable[str] = UNSET
    """A description of the line item"""

    notes: OptionalNullable[str] = UNSET
    """Notes about the line item"""

    unit_count: OptionalNullable[int] = Field(default=UNSET, alias="unitCount")
    """The number of units"""

    amount: OptionalNullable[float] = UNSET
    """The amount, in the currency given by currency"""

    currency: OptionalNullable[str] = UNSET
    """The ISO currency code for amount. Defaults to your base currency."""

    base_amount: OptionalNullable[float] = Field(default=UNSET, alias="baseAmount")
    """The amount converted to your base currency"""

    base_currency: OptionalNullable[str] = Field(default=UNSET, alias="baseCurrency")
    """Your base ISO currency code"""

    start_date: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="startDate")
    """(ISO format) The line item's start date"""

    end_date: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="endDate")
    """(ISO format) The line item's end date"""


class ContractLineItemDict(TypedDict):
    external_id: NotRequired[str | None]
    description: NotRequired[str | None]
    notes: NotRequired[str | None]
    unit_count: NotRequired[int | None]
    amount: NotRequired[float | None]
    currency: NotRequired[str | None]
    base_amount: NotRequired[float | None]
    base_currency: NotRequired[str | None]
    start_date: NotRequired[RFC3339DateTime | None]
    end_date: NotRequired[RFC3339DateTime | None]
