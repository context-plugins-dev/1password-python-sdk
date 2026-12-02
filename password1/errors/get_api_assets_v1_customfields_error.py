from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetApiAssetsV1CustomfieldsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetApiAssetsV1CustomfieldsError:
    def map(self, status_code: int, content: bytes) -> GetApiAssetsV1CustomfieldsErrorBody:
        match status_code:
            case 401 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_api_assets_v1_customfields_error_mapper: Final[
    ErrorMapper[GetApiAssetsV1CustomfieldsErrorBody]
] = _GetApiAssetsV1CustomfieldsError()
