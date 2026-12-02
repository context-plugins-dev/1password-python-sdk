from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_saa_s_manager_applications_api import ErrorSaaSManagerApplicationsApi

DeleteApiPeopleV1TeamsByIdErrorBody: TypeAlias = ErrorSaaSManagerApplicationsApi | RawError


@dataclass(frozen=True, slots=True)
class _DeleteApiPeopleV1TeamsByIdError:
    def map(self, status_code: int, content: bytes) -> DeleteApiPeopleV1TeamsByIdErrorBody:
        match status_code:
            case 400 | 404:
                return decode_json[ErrorSaaSManagerApplicationsApi](content)
            case 401 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_api_people_v1_teams_by_id_error_mapper: Final[
    ErrorMapper[DeleteApiPeopleV1TeamsByIdErrorBody]
] = _DeleteApiPeopleV1TeamsByIdError()
