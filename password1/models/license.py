from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel


class License(SdkBaseModel):
    """App license details"""

    model_config = ConfigDict(extra="forbid")

    name: OptionalNullable[str] = UNSET
    """The name of the license"""

    license_plan_id: OptionalNullable[str] = Field(default=UNSET, alias="licensePlanId")
    """The licence plan id"""

    start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startDate")
    """The date the license started"""

    renewal_date: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="renewalDate")
    """The renewal date of the license"""

    terminated_date: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="terminatedDate")
    """The date the license was terminated"""

    last_modified_dtm: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDtm")
    """The timestamp that this data was last updated at"""


class LicenseDict(TypedDict):
    name: NotRequired[str | None]
    license_plan_id: NotRequired[str | None]
    start_date: NotRequired[RFC3339DateTime]
    renewal_date: NotRequired[RFC3339DateTime | None]
    terminated_date: NotRequired[RFC3339DateTime | None]
    last_modified_dtm: NotRequired[RFC3339DateTime | None]
