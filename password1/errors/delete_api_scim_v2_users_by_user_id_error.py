from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_saa_s_manager_applications_api import ErrorSaaSManagerApplicationsApi

DeleteApiScimV2UsersByUserIdErrorBody: TypeAlias = ErrorSaaSManagerApplicationsApi | RawError


@dataclass(frozen=True, slots=True)
class _DeleteApiScimV2UsersByUserIdError:
    def map(self, status_code: int, content: bytes) -> DeleteApiScimV2UsersByUserIdErrorBody:
        match status_code:
            case 400 | 404:
                return decode_json[ErrorSaaSManagerApplicationsApi](content)
            case 401 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_api_scim_v2_users_by_user_id_error_mapper: Final[
    ErrorMapper[DeleteApiScimV2UsersByUserIdErrorBody]
] = _DeleteApiScimV2UsersByUserIdError()
