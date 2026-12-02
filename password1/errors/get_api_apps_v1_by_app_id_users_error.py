from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_saa_s_manager_applications_api import ErrorSaaSManagerApplicationsApi

GetApiAppsV1ByAppIdUsersErrorBody: TypeAlias = ErrorSaaSManagerApplicationsApi | RawError


@dataclass(frozen=True, slots=True)
class _GetApiAppsV1ByAppIdUsersError:
    def map(self, status_code: int, content: bytes) -> GetApiAppsV1ByAppIdUsersErrorBody:
        match status_code:
            case 400:
                return decode_json[ErrorSaaSManagerApplicationsApi](content)
            case 401 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_api_apps_v1_by_app_id_users_error_mapper: Final[
    ErrorMapper[GetApiAppsV1ByAppIdUsersErrorBody]
] = _GetApiAppsV1ByAppIdUsersError()
