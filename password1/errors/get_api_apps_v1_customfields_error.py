from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetApiAppsV1CustomfieldsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetApiAppsV1CustomfieldsError:
    def map(self, status_code: int, content: bytes) -> GetApiAppsV1CustomfieldsErrorBody:
        match status_code:
            case 401 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_api_apps_v1_customfields_error_mapper: Final[
    ErrorMapper[GetApiAppsV1CustomfieldsErrorBody]
] = _GetApiAppsV1CustomfieldsError()
