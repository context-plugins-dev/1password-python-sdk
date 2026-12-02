from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error1_password_connect_server_activity_api import Error1PasswordConnectServerActivityApi

CreateItemErrorBody: TypeAlias = Error1PasswordConnectServerActivityApi | RawError


@dataclass(frozen=True, slots=True)
class _CreateItemError:
    def map(self, status_code: int, content: bytes) -> CreateItemErrorBody:
        match status_code:
            case 400 | 401 | 404:
                return decode_json[Error1PasswordConnectServerActivityApi](content)
            case _:
                return RawError(status_code, content)


create_item_error_mapper: Final[ErrorMapper[CreateItemErrorBody]] = _CreateItemError()
