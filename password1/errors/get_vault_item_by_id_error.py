from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

GetVaultItemByIdErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetVaultItemByIdError:
    def map(self, status_code: int, content: bytes) -> GetVaultItemByIdErrorBody:
        match status_code:
            case 401 | 403 | 404:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


get_vault_item_by_id_error_mapper: Final[ErrorMapper[GetVaultItemByIdErrorBody]] = _GetVaultItemByIdError()
