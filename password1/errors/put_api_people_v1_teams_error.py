from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_saa_s_manager_applications_api import ErrorSaaSManagerApplicationsApi

PutApiPeopleV1TeamsErrorBody: TypeAlias = ErrorSaaSManagerApplicationsApi | RawError


@dataclass(frozen=True, slots=True)
class _PutApiPeopleV1TeamsError:
    def map(self, status_code: int, content: bytes) -> PutApiPeopleV1TeamsErrorBody:
        match status_code:
            case 400 | 404:
                return decode_json[ErrorSaaSManagerApplicationsApi](content)
            case 401 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_api_people_v1_teams_error_mapper: Final[ErrorMapper[PutApiPeopleV1TeamsErrorBody]] = _PutApiPeopleV1TeamsError()
