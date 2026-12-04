from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.connect_token400_error_post_connect_token import ConnectToken400ErrorPostConnectToken

PostConnectTokenErrorBody: TypeAlias = ConnectToken400ErrorPostConnectToken | RawError


@dataclass(frozen=True, slots=True)
class _PostConnectTokenError:
    def map(self, status_code: int, content: bytes) -> PostConnectTokenErrorBody:
        match status_code:
            case 400:
                return decode_json[ConnectToken400ErrorPostConnectToken](content)
            case _:
                return RawError(status_code, content)


post_connect_token_error_mapper: Final[ErrorMapper[PostConnectTokenErrorBody]] = _PostConnectTokenError()
