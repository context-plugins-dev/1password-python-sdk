<!-- Generated file — do not edit; regenerated with the SDK. -->

# Activity — operations

Accessor: `client.activity` · Source: `password1/apis/activity.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.activity.get_api_activity

- **Route**: `GET /activity`
- **Auth**: `connect_token`
- **Server**: `default_1_password_connect_activity_api`
- **Signature**: `def get_api_activity(*, limit: int | None = 50, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `offset` — query
- **Returns (parsed)**: `list[ApiRequest]`
- **Returns (raw)**: `ApiResult[list[ApiRequest], GetApiActivityErrorBody]`
- **Error**: `GetApiActivityErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiRequest` | `password1/models/api_request.py` |
| `GetApiActivityErrorBody` | `password1/errors/get_api_activity_error.py` |
| `ErrorResponse` | `password1/models/error_response.py` |

### client.activity.list_activity

- **Route**: `GET /v1/activity`
- **Server**: `default_1_password_connect_activity_api`
- **Signature**: `def list_activity(*, limit: int | None = 50, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `limit` — query · `offset` — query
- **Returns (parsed)**: `list[ApiRequest]`
- **Returns (raw)**: `ApiResult[list[ApiRequest], ListActivityErrorBody]`
- **Error**: `ListActivityErrorBody` — **Case A (typed)**
- **Error arms**: `Error1PasswordConnectActivityApi` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApiRequest` | `password1/models/api_request.py` |
| `ListActivityErrorBody` | `password1/errors/list_activity_error.py` |
| `Error1PasswordConnectActivityApi` | `password1/models/error1_password_connect_activity_api.py` |

