from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error1_password_events_audit_events_api import Error1PasswordEventsAuditEventsApi

ListSignInAttemptsV2ErrorBody: TypeAlias = Error1PasswordEventsAuditEventsApi | RawError


@dataclass(frozen=True, slots=True)
class _ListSignInAttemptsV2Error:
    def map(self, status_code: int, content: bytes) -> ListSignInAttemptsV2ErrorBody:
        match status_code:
            case 401 | 429:
                return decode_json[Error1PasswordEventsAuditEventsApi](content)
            case _:
                return RawError(status_code, content)


list_sign_in_attempts_v2_error_mapper: Final[ErrorMapper[ListSignInAttemptsV2ErrorBody]] = _ListSignInAttemptsV2Error()
