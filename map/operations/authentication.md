<!-- Generated file — do not edit; regenerated with the SDK. -->

# Authentication — operations

Accessor: `client.authentication` · Source: `password1/apis/authentication.py` · 2 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.authentication.get_connect_authorize

- **Route**: `GET /connect/authorize`
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def get_connect_authorize(response_type: str, client_id: str, redirect_uri: str, scope: str, *, state: str | None = None, prompt: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `response_type`, `client_id`, `redirect_uri`, `scope`
- **Params**: `response_type` — query · `client_id` — query · `redirect_uri` — query · `scope` — query · `state` — query · `prompt` — query
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

### client.authentication.post_connect_token

- **Route**: `POST /connect/token`
- **Auth**: `client_basic_auth`
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def post_connect_token(grant_type: GrantTypeOrStr, *, scope: str | None = None, code: str | None = None, redirect_uri: str | None = None, refresh_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `grant_type`
- **Params**: `grant_type` — form field · `scope` — form field · `code` — form field · `redirect_uri` — form field · `refresh_token` — form field
- **Returns (parsed)**: `TokenResponse`
- **Returns (raw)**: `ApiResult[TokenResponse, PostConnectTokenErrorBody]`
- **Error**: `PostConnectTokenErrorBody` — **Case A (typed)**
- **Error arms**: `ConnectToken400ErrorPostConnectToken` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GrantTypeOrStr` | `password1/models/enums/grant_type.py` |
| `TokenResponse` | `password1/models/token_response.py` |
| `PostConnectTokenErrorBody` | `password1/errors/post_connect_token_error.py` |
| `ConnectToken400ErrorPostConnectToken` | `password1/models/connect_token400_error_post_connect_token.py` |

