from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_saa_s_manager_applications_api import ErrorSaaSManagerApplicationsApi

GetApiContractsV1ErrorBody: TypeAlias = ErrorSaaSManagerApplicationsApi | RawError


@dataclass(frozen=True, slots=True)
class _GetApiContractsV1Error:
    def map(self, status_code: int, content: bytes) -> GetApiContractsV1ErrorBody:
        match status_code:
            case 400:
                return decode_json[ErrorSaaSManagerApplicationsApi](content)
            case 401 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_api_contracts_v1_error_mapper: Final[ErrorMapper[GetApiContractsV1ErrorBody]] = _GetApiContractsV1Error()
