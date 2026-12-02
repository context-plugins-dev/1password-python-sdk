from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_saa_s_manager_applications_api import ErrorSaaSManagerApplicationsApi

PutApiPeopleV1ByIdErrorBody: TypeAlias = ErrorSaaSManagerApplicationsApi | RawError


@dataclass(frozen=True, slots=True)
class _PutApiPeopleV1ByIdError:
    def map(self, status_code: int, content: bytes) -> PutApiPeopleV1ByIdErrorBody:
        match status_code:
            case 400 | 404 | 409:
                return decode_json[ErrorSaaSManagerApplicationsApi](content)
            case 401 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_api_people_v1_by_id_error_mapper: Final[ErrorMapper[PutApiPeopleV1ByIdErrorBody]] = _PutApiPeopleV1ByIdError()
