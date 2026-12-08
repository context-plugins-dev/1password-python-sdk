from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.category import CategoryOrStr
from .enums.state import StateOrStr
from .field_model import FieldModel, FieldModelDict
from .file1_password_connect_items_api import File1PasswordConnectItemsApi, File1PasswordConnectItemsApiDict
from .section_full_item import SectionFullItem, SectionFullItemDict
from .url_with_label import UrlWithLabel, UrlWithLabelDict
from .vault1_password_connect_items_api import Vault1PasswordConnectItemsApi, Vault1PasswordConnectItemsApiDict


class FullItem(SdkBaseModel):
    id: Optional[str] = UNSET
    title: Optional[str] = UNSET
    vault: Vault1PasswordConnectItemsApi
    category: CategoryOrStr
    urls: Optional[list[UrlWithLabel]] = UNSET
    favorite: bool = False
    tags: Optional[list[str]] = UNSET
    version: Optional[int] = UNSET
    state: Optional[StateOrStr] = UNSET
    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    last_edited_by: Optional[str] = Field(default=UNSET, alias="lastEditedBy")
    sections: Optional[list[SectionFullItem]] = UNSET
    fields: Optional[list[FieldModel]] = UNSET
    files: Optional[list[File1PasswordConnectItemsApi]] = UNSET


class FullItemDict(TypedDict):
    id: NotRequired[str]
    title: NotRequired[str]
    vault: Vault1PasswordConnectItemsApiDict
    category: CategoryOrStr
    urls: NotRequired[list[UrlWithLabelDict]]
    favorite: NotRequired[bool]
    tags: NotRequired[list[str]]
    version: NotRequired[int]
    state: NotRequired[StateOrStr]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    last_edited_by: NotRequired[str]
    sections: NotRequired[list[SectionFullItemDict]]
    fields: NotRequired[list[FieldModelDict]]
    files: NotRequired[list[File1PasswordConnectItemsApiDict]]
