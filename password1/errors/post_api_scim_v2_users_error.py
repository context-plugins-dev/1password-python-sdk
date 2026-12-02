from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_saa_s_manager_applications_api import ErrorSaaSManagerApplicationsApi

PostApiScimV2UsersErrorBody: TypeAlias = ErrorSaaSManagerApplicationsApi | RawError


@dataclass(frozen=True, slots=True)
class _PostApiScimV2UsersError:
    def map(self, status_code: int, content: bytes) -> PostApiScimV2UsersErrorBody:
        match status_code:
            case 400 | 409:
                return decode_json[ErrorSaaSManagerApplicationsApi](content)
            case 401 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


post_api_scim_v2_users_error_mapper: Final[ErrorMapper[PostApiScimV2UsersErrorBody]] = _PostApiScimV2UsersError()
