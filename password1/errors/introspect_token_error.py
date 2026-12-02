from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error1_password_events_audit_events_api import Error1PasswordEventsAuditEventsApi

IntrospectTokenErrorBody: TypeAlias = Error1PasswordEventsAuditEventsApi | RawError


@dataclass(frozen=True, slots=True)
class _IntrospectTokenError:
    def map(self, status_code: int, content: bytes) -> IntrospectTokenErrorBody:
        match status_code:
            case 401:
                return decode_json[Error1PasswordEventsAuditEventsApi](content)
            case _:
                return RawError(status_code, content)


introspect_token_error_mapper: Final[ErrorMapper[IntrospectTokenErrorBody]] = _IntrospectTokenError()
