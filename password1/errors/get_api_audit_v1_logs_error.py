from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_saa_s_manager_applications_api import ErrorSaaSManagerApplicationsApi

GetApiAuditV1LogsErrorBody: TypeAlias = ErrorSaaSManagerApplicationsApi | RawError


@dataclass(frozen=True, slots=True)
class _GetApiAuditV1LogsError:
    def map(self, status_code: int, content: bytes) -> GetApiAuditV1LogsErrorBody:
        match status_code:
            case 400:
                return decode_json[ErrorSaaSManagerApplicationsApi](content)
            case _:
                return RawError(status_code, content)


get_api_audit_v1_logs_error_mapper: Final[ErrorMapper[GetApiAuditV1LogsErrorBody]] = _GetApiAuditV1LogsError()
