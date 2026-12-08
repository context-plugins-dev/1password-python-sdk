from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

DownloadFileByIdErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _DownloadFileByIdError:
    def map(self, status_code: int, content: bytes) -> DownloadFileByIdErrorBody:
        match status_code:
            case 401 | 404:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


download_file_by_id_error_mapper: Final[ErrorMapper[DownloadFileByIdErrorBody]] = _DownloadFileByIdError()
