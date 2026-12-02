<!-- Generated file — do not edit; regenerated with the SDK. -->

# Accounts — operations

Accessor: `client.accounts` · Source: `password1/apis/accounts.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.accounts.create_partner_account

- **Route**: `POST /partners/accounts`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def create_partner_account(body: CreateAccountRequest | CreateAccountRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Account`
- **Returns (raw)**: `ApiResult[Account, CreatePartnerAccountErrorBody]`
- **Error**: `CreatePartnerAccountErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 409] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateAccountRequest` | `password1/models/create_account_request.py` |
| `CreateAccountRequestDict` | `password1/models/create_account_request.py` |
| `Account` | `password1/models/account.py` |
| `CreatePartnerAccountErrorBody` | `password1/errors/create_partner_account_error.py` |
| `Error` | `password1/models/error.py` |

### client.accounts.delete_partner_account

- **Route**: `DELETE /partners/accounts/{accountUid}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def delete_partner_account(account_uid: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_uid`
- **Params**: `account_uid` — path `accountUid`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeletePartnerAccountErrorBody]`
- **Error**: `DeletePartnerAccountErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeletePartnerAccountErrorBody` | `password1/errors/delete_partner_account_error.py` |
| `Error` | `password1/models/error.py` |

### client.accounts.get_partner_account

- **Route**: `GET /partners/accounts/{accountUid}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def get_partner_account(account_uid: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_uid`
- **Params**: `account_uid` — path `accountUid`
- **Returns (parsed)**: `Account`
- **Returns (raw)**: `ApiResult[Account, GetPartnerAccountErrorBody]`
- **Error**: `GetPartnerAccountErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [401, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Account` | `password1/models/account.py` |
| `GetPartnerAccountErrorBody` | `password1/errors/get_partner_account_error.py` |
| `Error` | `password1/models/error.py` |

### client.accounts.update_partner_account

- **Route**: `PATCH /partners/accounts/{accountUid}`
- **Auth**: `bearer_auth`
- **Server**: `default`
- **Signature**: `def update_partner_account(account_uid: str, body: UpdateAccountRequest | UpdateAccountRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_uid`, `body`
- **Params**: `account_uid` — path `accountUid` · `body` — JSON body
- **Returns (parsed)**: `Account`
- **Returns (raw)**: `ApiResult[Account, UpdatePartnerAccountErrorBody]`
- **Error**: `UpdatePartnerAccountErrorBody` — **Case A (typed)**
- **Error arms**: `Error` [400, 401, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UpdateAccountRequest` | `password1/models/update_account_request.py` |
| `UpdateAccountRequestDict` | `password1/models/update_account_request.py` |
| `Account` | `password1/models/account.py` |
| `UpdatePartnerAccountErrorBody` | `password1/errors/update_partner_account_error.py` |
| `Error` | `password1/models/error.py` |

