from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetItemFilesErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetItemFilesError:
    def map(self, status_code: int, content: bytes) -> GetItemFilesErrorBody:
        match status_code:
            case 401 | 404 | 413:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_item_files_error_mapper: Final[ErrorMapper[GetItemFilesErrorBody]] = _GetItemFilesError()
