<!-- Generated file — do not edit; regenerated with the SDK. -->

# Workflows — operations

Accessor: `client.workflows` · Source: `password1/apis/workflows.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.workflows.get_api_workflows_v1

- **Route**: `GET /api/workflows/v1`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `Workflows.Read`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def get_api_workflows_v1(*, filter_: str | None = None, q: str | None = None, since: RFC3339DateTime | None = None, until: RFC3339DateTime | None = None, after: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `filter_` — query `filter` · `q` — query · `since` — query · `until` — query · `after` — query · `limit` — query
- **Returns (parsed)**: `WorkflowPage`
- **Returns (raw)**: `ApiResult[WorkflowPage, GetApiWorkflowsV1ErrorBody]`
- **Error**: `GetApiWorkflowsV1ErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [400] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `WorkflowPage` | `password1/models/workflow_page.py` |
| `GetApiWorkflowsV1ErrorBody` | `password1/errors/get_api_workflows_v1_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

### client.workflows.get_api_workflows_v1_by_workflow_id

- **Route**: `GET /api/workflows/v1/{workflowId}`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `Workflows.Read`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def get_api_workflows_v1_by_workflow_id(workflow_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_id`
- **Params**: `workflow_id` — path `workflowId`
- **Returns (parsed)**: `WorkflowPage`
- **Returns (raw)**: `ApiResult[WorkflowPage, GetApiWorkflowsV1ByWorkflowIdErrorBody]`
- **Error**: `GetApiWorkflowsV1ByWorkflowIdErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [400] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `WorkflowPage` | `password1/models/workflow_page.py` |
| `GetApiWorkflowsV1ByWorkflowIdErrorBody` | `password1/errors/get_api_workflows_v1_by_workflow_id_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

### client.workflows.get_api_workflows_v1_by_workflow_id_runs

- **Route**: `GET /api/workflows/v1/{workflowId}/runs`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `Workflows.Runs.Read`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def get_api_workflows_v1_by_workflow_id_runs(workflow_id: str, *, filter_: str | None = None, q: str | None = None, since: RFC3339DateTime | None = None, until: RFC3339DateTime | None = None, after: str | None = None, limit: int | None = 100, variables: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_id`
- **Params**: `workflow_id` — path `workflowId` · `filter_` — query `filter` · `q` — query · `since` — query · `until` — query · `after` — query · `limit` — query · `variables` — query
- **Returns (parsed)**: `WorkflowRunPage`
- **Returns (raw)**: `ApiResult[WorkflowRunPage, GetApiWorkflowsV1ByWorkflowIdRunsErrorBody]`
- **Error**: `GetApiWorkflowsV1ByWorkflowIdRunsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [400, 404] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `WorkflowRunPage` | `password1/models/workflow_run_page.py` |
| `GetApiWorkflowsV1ByWorkflowIdRunsErrorBody` | `password1/errors/get_api_workflows_v1_by_workflow_id_runs_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

### client.workflows.get_api_workflows_v1_by_workflow_id_runs_by_run_id

- **Route**: `GET /api/workflows/v1/{workflowId}/runs/{runId}`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `Workflows.Runs.Read`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def get_api_workflows_v1_by_workflow_id_runs_by_run_id(workflow_id: str, run_id: str, *, variables: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_id`, `run_id`
- **Params**: `workflow_id` — path `workflowId` · `run_id` — path `runId` · `variables` — query
- **Returns (parsed)**: `WorkflowRunPage`
- **Returns (raw)**: `ApiResult[WorkflowRunPage, GetApiWorkflowsV1ByWorkflowIdRunsByRunIdErrorBody]`
- **Error**: `GetApiWorkflowsV1ByWorkflowIdRunsByRunIdErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [400, 404] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `WorkflowRunPage` | `password1/models/workflow_run_page.py` |
| `GetApiWorkflowsV1ByWorkflowIdRunsByRunIdErrorBody` | `password1/errors/get_api_workflows_v1_by_workflow_id_runs_by_run_id_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

### client.workflows.post_api_workflows_v1_by_workflow_id_runs_by_run_id_fired_signals_by_activity_id_by_signal_name

- **Route**: `POST /api/workflows/v1/{workflowId}/runs/{runId}/firedSignals/{activityId}/{signalName}`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `Workflows.Runs.Execute`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def post_api_workflows_v1_by_workflow_id_runs_by_run_id_fired_signals_by_activity_id_by_signal_name(workflow_id: str, run_id: str, activity_id: str, signal_name: str, *, iteration_id: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `workflow_id`, `run_id`, `activity_id`, `signal_name`
- **Params**: `workflow_id` — path `workflowId` · `run_id` — path `runId` · `activity_id` — path `activityId` · `signal_name` — path `signalName` · `iteration_id` — query `iterationId`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PostApiWorkflowsV1ByWorkflowIdRunsByRunIdFiredSignalsByActivityIdBySignalNameErrorBody]`
- **Error**: `PostApiWorkflowsV1ByWorkflowIdRunsByRunIdFiredSignalsByActivityIdBySignalNameErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [400, 404, 409] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `PostApiWorkflowsV1ByWorkflowIdRunsByRunIdFiredSignalsByActivityIdBySignalNameErrorBody` | `password1/errors/post_api_workflows_v1_by_workflow_id_runs_by_run_id_fired_signals_by_activity_id_by_signal_name_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

