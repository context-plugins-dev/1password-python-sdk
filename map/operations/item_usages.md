<!-- Generated file — do not edit; regenerated with the SDK. -->

# ItemUsages — operations

Accessor: `client.item_usages` · Source: `password1/apis/item_usages.py` · 1 operation

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.item_usages.list_item_usages_v2

- **Route**: `POST /api/v2/itemusages`
- **Auth**: `bearer_auth`
- **Server**: `default_1_password_events_audit_events_api`
- **Signature**: `def list_item_usages_v2(body: EventRequest | EventRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ItemUsageResponse`
- **Returns (raw)**: `ApiResult[ItemUsageResponse, ListItemUsagesV2ErrorBody]`
- **Error**: `ListItemUsagesV2ErrorBody` — **Case A (typed)**
- **Error arms**: `Error1PasswordEventsAuditEventsApi` [401, 429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EventRequest` | `password1/models/event_request.py` |
| `EventRequestDict` | `password1/models/event_request.py` |
| `ItemUsageResponse` | `password1/models/item_usage_response.py` |
| `ListItemUsagesV2ErrorBody` | `password1/errors/list_item_usages_v2_error.py` |
| `Error1PasswordEventsAuditEventsApi` | `password1/models/error1_password_events_audit_events_api.py` |

