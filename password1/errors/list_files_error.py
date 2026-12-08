from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error1_password_connect_activity_api import Error1PasswordConnectActivityApi

ListFilesErrorBody: TypeAlias = Error1PasswordConnectActivityApi | RawError


@dataclass(frozen=True, slots=True)
class _ListFilesError:
    def map(self, status_code: int, content: bytes) -> ListFilesErrorBody:
        match status_code:
            case 401 | 404:
                return decode_json[Error1PasswordConnectActivityApi](content)
            case _:
                return RawError(status_code, content)


list_files_error_mapper: Final[ErrorMapper[ListFilesErrorBody]] = _ListFilesError()
