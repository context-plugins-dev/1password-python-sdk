from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetApiAppsV1CategoriesErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetApiAppsV1CategoriesError:
    def map(self, status_code: int, content: bytes) -> GetApiAppsV1CategoriesErrorBody:
        match status_code:
            case 401 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_api_apps_v1_categories_error_mapper: Final[
    ErrorMapper[GetApiAppsV1CategoriesErrorBody]
] = _GetApiAppsV1CategoriesError()
