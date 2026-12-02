from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error1_password_connect_server_activity_api import Error1PasswordConnectServerActivityApi

GetFileContentErrorBody: TypeAlias = Error1PasswordConnectServerActivityApi | RawError


@dataclass(frozen=True, slots=True)
class _GetFileContentError:
    def map(self, status_code: int, content: bytes) -> GetFileContentErrorBody:
        match status_code:
            case 401 | 404:
                return decode_json[Error1PasswordConnectServerActivityApi](content)
            case _:
                return RawError(status_code, content)


get_file_content_error_mapper: Final[ErrorMapper[GetFileContentErrorBody]] = _GetFileContentError()
