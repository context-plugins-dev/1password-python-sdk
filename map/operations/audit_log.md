<!-- Generated file — do not edit; regenerated with the SDK. -->

# AuditLog — operations

Accessor: `client.audit_log` · Source: `password1/apis/audit_log.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.audit_log.get_api_audit_v1_logs

- **Route**: `GET /api/audit/v1/logs`
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def get_api_audit_v1_logs(*, filter_: str | None = None, q: str | None = None, since: RFC3339DateTime | None = None, until: RFC3339DateTime | None = None, after: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `filter_` — query `filter` · `q` — query · `since` — query · `until` — query · `after` — query · `limit` — query
- **Returns (parsed)**: `LogEvents`
- **Returns (raw)**: `ApiResult[LogEvents, GetApiAuditV1LogsErrorBody]`
- **Error**: `GetApiAuditV1LogsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `LogEvents` | `password1/models/log_events.py` |
| `GetApiAuditV1LogsErrorBody` | `password1/errors/get_api_audit_v1_logs_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

