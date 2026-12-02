<!-- Generated file — do not edit; regenerated with the SDK. -->

# SignInAttempts — operations

Accessor: `client.sign_in_attempts` · Source: `password1/apis/sign_in_attempts.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.sign_in_attempts.list_sign_in_attempts_v2

- **Route**: `POST /api/v2/signinattempts`
- **Auth**: `bearer_auth`
- **Server**: `default_1_password_events_audit_events_api`
- **Signature**: `def list_sign_in_attempts_v2(body: EventRequest | EventRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `SignInAttemptResponse`
- **Returns (raw)**: `ApiResult[SignInAttemptResponse, ListSignInAttemptsV2ErrorBody]`
- **Error**: `ListSignInAttemptsV2ErrorBody` — **Case A (typed)**
- **Error arms**: `Error1PasswordEventsAuditEventsApi` [401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EventRequest` | `password1/models/event_request.py` |
| `EventRequestDict` | `password1/models/event_request.py` |
| `SignInAttemptResponse` | `password1/models/sign_in_attempt_response.py` |
| `ListSignInAttemptsV2ErrorBody` | `password1/errors/list_sign_in_attempts_v2_error.py` |
| `Error1PasswordEventsAuditEventsApi` | `password1/models/error1_password_events_audit_events_api.py` |

