from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_response import ErrorResponse

UpdateVaultItemErrorBody: TypeAlias = ErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _UpdateVaultItemError:
    def map(self, status_code: int, content: bytes) -> UpdateVaultItemErrorBody:
        match status_code:
            case 400 | 401 | 403 | 404:
                return decode_json[ErrorResponse](content)
            case _:
                return RawError(status_code, content)


update_vault_item_error_mapper: Final[ErrorMapper[UpdateVaultItemErrorBody]] = _UpdateVaultItemError()
