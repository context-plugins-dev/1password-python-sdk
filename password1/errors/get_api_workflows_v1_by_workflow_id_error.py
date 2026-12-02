from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_saa_s_manager_applications_api import ErrorSaaSManagerApplicationsApi

GetApiWorkflowsV1ByWorkflowIdErrorBody: TypeAlias = ErrorSaaSManagerApplicationsApi | RawError


@dataclass(frozen=True, slots=True)
class _GetApiWorkflowsV1ByWorkflowIdError:
    def map(self, status_code: int, content: bytes) -> GetApiWorkflowsV1ByWorkflowIdErrorBody:
        match status_code:
            case 400:
                return decode_json[ErrorSaaSManagerApplicationsApi](content)
            case 401 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_api_workflows_v1_by_workflow_id_error_mapper: Final[
    ErrorMapper[GetApiWorkflowsV1ByWorkflowIdErrorBody]
] = _GetApiWorkflowsV1ByWorkflowIdError()
