from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error_saa_s_manager_applications_api import ErrorSaaSManagerApplicationsApi

PostApiWorkflowsV1ByWorkflowIdRunsByRunIdFiredSignalsByActivityIdBySignalNameErrorBody: TypeAlias = (
    ErrorSaaSManagerApplicationsApi | RawError
)


@dataclass(frozen=True, slots=True)
class _PostApiWorkflowsV1ByWorkflowIdRunsByRunIdFiredSignalsByActivityIdBySignalNameError:
    def map(
        self, status_code: int, content: bytes
    ) -> PostApiWorkflowsV1ByWorkflowIdRunsByRunIdFiredSignalsByActivityIdBySignalNameErrorBody:
        match status_code:
            case 400 | 404 | 409:
                return decode_json[ErrorSaaSManagerApplicationsApi](content)
            case 401 | 403:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


post_api_workflows_v1_by_workflow_id_runs_by_run_id_fired_signals_by_activity_id_by_signal_name_error_mapper: Final[
    ErrorMapper[PostApiWorkflowsV1ByWorkflowIdRunsByRunIdFiredSignalsByActivityIdBySignalNameErrorBody]
] = _PostApiWorkflowsV1ByWorkflowIdRunsByRunIdFiredSignalsByActivityIdBySignalNameError()
