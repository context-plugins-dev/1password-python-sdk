from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_saa_s_manager_applications_api import ErrorSaaSManagerApplicationsApi

GetApiScimV2UsersByUserIdErrorBody: TypeAlias = ErrorSaaSManagerApplicationsApi | RawError


@dataclass(frozen=True, slots=True)
class _GetApiScimV2UsersByUserIdError:
    def map(self, status_code: int, content: bytes) -> GetApiScimV2UsersByUserIdErrorBody:
        match status_code:
            case 404:
                return decode_json[ErrorSaaSManagerApplicationsApi](content)
            case _:
                return RawError(status_code, content)


get_api_scim_v2_users_by_user_id_error_mapper: Final[
    ErrorMapper[GetApiScimV2UsersByUserIdErrorBody]
] = _GetApiScimV2UsersByUserIdError()
