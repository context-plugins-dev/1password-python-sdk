from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_saa_s_manager_applications_api import ErrorSaaSManagerApplicationsApi

DeleteApiContractsV1ByIdErrorBody: TypeAlias = ErrorSaaSManagerApplicationsApi | RawError


@dataclass(frozen=True, slots=True)
class _DeleteApiContractsV1ByIdError:
    def map(self, status_code: int, content: bytes) -> DeleteApiContractsV1ByIdErrorBody:
        match status_code:
            case 401 | 403:
                return RawError(status_code, content)
            case 404:
                return decode_json[ErrorSaaSManagerApplicationsApi](content)
            case _:
                return RawError(status_code, content)


delete_api_contracts_v1_by_id_error_mapper: Final[
    ErrorMapper[DeleteApiContractsV1ByIdErrorBody]
] = _DeleteApiContractsV1ByIdError()
