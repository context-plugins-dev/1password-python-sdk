from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.connect_token400_error1 import ConnectToken400Error1

PostConnectTokenErrorBody: TypeAlias = ConnectToken400Error1 | RawError


@dataclass(frozen=True, slots=True)
class _PostConnectTokenError:
    def map(self, status_code: int, content: bytes) -> PostConnectTokenErrorBody:
        match status_code:
            case 400:
                return decode_json[ConnectToken400Error1](content)
            case _:
                return RawError(status_code, content)


post_connect_token_error_mapper: Final[ErrorMapper[PostConnectTokenErrorBody]] = _PostConnectTokenError()
