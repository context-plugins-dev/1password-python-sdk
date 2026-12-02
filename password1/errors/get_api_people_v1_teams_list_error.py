from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetApiPeopleV1TeamsListErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetApiPeopleV1TeamsListError:
    def map(self, status_code: int, content: bytes) -> GetApiPeopleV1TeamsListErrorBody:
        match status_code:
            case 401 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_api_people_v1_teams_list_error_mapper: Final[
    ErrorMapper[GetApiPeopleV1TeamsListErrorBody]
] = _GetApiPeopleV1TeamsListError()
