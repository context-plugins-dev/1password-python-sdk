from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .contract_document import ContractDocument, ContractDocumentDict
from .contract_line_item import ContractLineItem, ContractLineItemDict
from .enums.app_license_payment_method import AppLicensePaymentMethodOrStr
from .enums.contract_type import ContractTypeOrStr
from .user_info import UserInfo, UserInfoDict


class Contract(SdkBaseModel):
    """A contract"""

    model_config = ConfigDict(extra="forbid")

    id: OptionalNullable[str] = UNSET
    """The contract's SaaS Manager ID. Supply to update an existing contract."""

    external_id: OptionalNullable[str] = Field(default=UNSET, alias="externalId")
    """Your own external ID for the contract. Supply to match an existing contract on update."""

    ref: OptionalNullable[str] = UNSET
    """A reference for the contract, e.g. a PO number"""

    type_: Optional[ContractTypeOrStr] = Field(default=UNSET, alias="type")
    """The contract type"""

    vendor_name: OptionalNullable[str] = Field(default=UNSET, alias="vendorName")
    """The vendor name"""

    start_date: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="startDate")
    """(ISO format) The contract's start date"""

    agreement_date: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="agreementDate")
    """(ISO format) The agreement date. Defaults to now on creation."""

    renewal_date: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="renewalDate")
    """(ISO format) The renewal date"""

    is_rolling: OptionalNullable[bool] = Field(default=UNSET, alias="isRolling")
    """Whether the contract is a rolling contract"""

    termination_notice_days: OptionalNullable[int] = Field(default=UNSET, alias="terminationNoticeDays")
    """The number of days' notice required to terminate the contract"""

    is_automatic_renewal: OptionalNullable[bool] = Field(default=UNSET, alias="isAutomaticRenewal")
    """Whether the contract renews automatically"""

    notes: OptionalNullable[str] = UNSET
    """Notes about the contract"""

    payment_method: Optional[AppLicensePaymentMethodOrStr] = Field(default=UNSET, alias="paymentMethod")
    """The payment method"""

    business_owner_email: OptionalNullable[str] = Field(default=UNSET, alias="businessOwnerEmail")
    """The email address of the contract's business owner"""

    line_items: OptionalNullable[list[ContractLineItem]] = Field(default=UNSET, alias="lineItems")
    """The contract's line items"""

    documents: OptionalNullable[list[ContractDocument]] = UNSET
    """Documents linked to the contract"""

    created_by: Optional[UserInfo] = Field(default=UNSET, alias="createdBy")
    """The user that created the contract record"""

    created_dtm: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="createdDtm")
    """The timestamp for when the contract record was created"""

    last_modified_by: Optional[UserInfo] = Field(default=UNSET, alias="lastModifiedBy")
    """The user that last modified the contract record"""

    last_modified_dtm: OptionalNullable[RFC3339DateTime] = Field(default=UNSET, alias="lastModifiedDtm")
    """The timestamp for when the contract record was last modified"""


class ContractDict(TypedDict):
    id: NotRequired[str | None]
    external_id: NotRequired[str | None]
    ref: NotRequired[str | None]
    type_: NotRequired[ContractTypeOrStr]
    vendor_name: NotRequired[str | None]
    start_date: NotRequired[RFC3339DateTime | None]
    agreement_date: NotRequired[RFC3339DateTime | None]
    renewal_date: NotRequired[RFC3339DateTime | None]
    is_rolling: NotRequired[bool | None]
    termination_notice_days: NotRequired[int | None]
    is_automatic_renewal: NotRequired[bool | None]
    notes: NotRequired[str | None]
    payment_method: NotRequired[AppLicensePaymentMethodOrStr]
    business_owner_email: NotRequired[str | None]
    line_items: NotRequired[list[ContractLineItemDict] | None]
    documents: NotRequired[list[ContractDocumentDict] | None]
    created_by: NotRequired[UserInfoDict]
    created_dtm: NotRequired[RFC3339DateTime | None]
    last_modified_by: NotRequired[UserInfoDict]
    last_modified_dtm: NotRequired[RFC3339DateTime | None]
