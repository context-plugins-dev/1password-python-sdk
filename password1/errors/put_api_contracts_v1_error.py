from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_saa_s_manager_applications_api import ErrorSaaSManagerApplicationsApi

PutApiContractsV1ErrorBody: TypeAlias = ErrorSaaSManagerApplicationsApi | RawError


@dataclass(frozen=True, slots=True)
class _PutApiContractsV1Error:
    def map(self, status_code: int, content: bytes) -> PutApiContractsV1ErrorBody:
        match status_code:
            case 400:
                return decode_json[ErrorSaaSManagerApplicationsApi](content)
            case 401 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


put_api_contracts_v1_error_mapper: Final[ErrorMapper[PutApiContractsV1ErrorBody]] = _PutApiContractsV1Error()
