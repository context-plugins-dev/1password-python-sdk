from __future__ import annotations

from uuid import UUID

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.type1_password_connect_server_vaults_api import Type1PasswordConnectServerVaultsApiOrStr


class Vault1PasswordConnectServerVaultsApi(SdkBaseModel):
    """Represents a 1Password vault that contains items. Vaults are used to organize and control access to secrets."""

    id: Optional[UUID] = UNSET
    """The unique identifier for the vault."""

    name: Optional[str] = UNSET
    """The name of the vault."""

    description: Optional[str] = UNSET
    """A description of the vault's purpose."""

    attribute_version: Optional[int] = Field(default=UNSET, alias="attributeVersion")
    """The version of the vault attributes."""

    content_version: Optional[int] = Field(default=UNSET, alias="contentVersion")
    """The version of the vault contents."""

    items: Optional[int] = UNSET
    """The number of items in the vault."""

    type_: Optional[Type1PasswordConnectServerVaultsApiOrStr] = Field(default=UNSET, alias="type")
    """The type of the vault."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The date and time the vault was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The date and time the vault was last updated."""


class Vault1PasswordConnectServerVaultsApiDict(TypedDict):
    id: NotRequired[UUID]
    name: NotRequired[str]
    description: NotRequired[str]
    attribute_version: NotRequired[int]
    content_version: NotRequired[int]
    items: NotRequired[int]
    type_: NotRequired[Type1PasswordConnectServerVaultsApiOrStr]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
