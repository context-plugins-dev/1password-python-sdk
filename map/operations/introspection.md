<!-- Generated file — do not edit; regenerated with the SDK. -->

# Introspection — operations

Accessor: `client.introspection` · Source: `password1/apis/introspection.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.introspection.introspect_token

- **Route**: `GET /api/v1/introspect`
- **Auth**: `bearer_auth`
- **Server**: `default_1_password_events_audit_events_api`
- **Signature**: `def introspect_token(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `TokenIntrospection`
- **Returns (raw)**: `ApiResult[TokenIntrospection, IntrospectTokenErrorBody]`
- **Error**: `IntrospectTokenErrorBody` — **Case A (typed)**
- **Error arms**: `Error1PasswordEventsAuditEventsApi` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TokenIntrospection` | `password1/models/token_introspection.py` |
| `IntrospectTokenErrorBody` | `password1/errors/introspect_token_error.py` |
| `Error1PasswordEventsAuditEventsApi` | `password1/models/error1_password_events_audit_events_api.py` |

