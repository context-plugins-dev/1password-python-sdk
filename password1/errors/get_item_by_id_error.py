from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error1_password_connect_activity_api import Error1PasswordConnectActivityApi

GetItemByIdErrorBody: TypeAlias = Error1PasswordConnectActivityApi | RawError


@dataclass(frozen=True, slots=True)
class _GetItemByIdError:
    def map(self, status_code: int, content: bytes) -> GetItemByIdErrorBody:
        match status_code:
            case 401 | 404:
                return decode_json[Error1PasswordConnectActivityApi](content)
            case _:
                return RawError(status_code, content)


get_item_by_id_error_mapper: Final[ErrorMapper[GetItemByIdErrorBody]] = _GetItemByIdError()
