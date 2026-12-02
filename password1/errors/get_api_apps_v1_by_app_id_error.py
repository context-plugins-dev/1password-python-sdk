from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_saa_s_manager_applications_api import ErrorSaaSManagerApplicationsApi

GetApiAppsV1ByAppIdErrorBody: TypeAlias = ErrorSaaSManagerApplicationsApi | RawError


@dataclass(frozen=True, slots=True)
class _GetApiAppsV1ByAppIdError:
    def map(self, status_code: int, content: bytes) -> GetApiAppsV1ByAppIdErrorBody:
        match status_code:
            case 400 | 404:
                return decode_json[ErrorSaaSManagerApplicationsApi](content)
            case 401 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_api_apps_v1_by_app_id_error_mapper: Final[ErrorMapper[GetApiAppsV1ByAppIdErrorBody]] = _GetApiAppsV1ByAppIdError()
