from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_saa_s_manager_applications_api import ErrorSaaSManagerApplicationsApi

GetApiScimV2UsersErrorBody: TypeAlias = ErrorSaaSManagerApplicationsApi | RawError


@dataclass(frozen=True, slots=True)
class _GetApiScimV2UsersError:
    def map(self, status_code: int, content: bytes) -> GetApiScimV2UsersErrorBody:
        match status_code:
            case 400:
                return decode_json[ErrorSaaSManagerApplicationsApi](content)
            case _:
                return RawError(status_code, content)


get_api_scim_v2_users_error_mapper: Final[ErrorMapper[GetApiScimV2UsersErrorBody]] = _GetApiScimV2UsersError()
