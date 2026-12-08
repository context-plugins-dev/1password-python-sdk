from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Vault1PasswordConnectItemsApi(SdkBaseModel):
    id: str


class Vault1PasswordConnectItemsApiDict(TypedDict):
    id: str
