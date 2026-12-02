from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_saa_s_manager_applications_api import ErrorSaaSManagerApplicationsApi

PatchApiPeopleV1ByIdErrorBody: TypeAlias = ErrorSaaSManagerApplicationsApi | RawError


@dataclass(frozen=True, slots=True)
class _PatchApiPeopleV1ByIdError:
    def map(self, status_code: int, content: bytes) -> PatchApiPeopleV1ByIdErrorBody:
        match status_code:
            case 400 | 404 | 409:
                return decode_json[ErrorSaaSManagerApplicationsApi](content)
            case 401 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


patch_api_people_v1_by_id_error_mapper: Final[ErrorMapper[PatchApiPeopleV1ByIdErrorBody]] = _PatchApiPeopleV1ByIdError()
