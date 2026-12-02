<!-- Generated file — do not edit; regenerated with the SDK. -->

# Items — operations

Accessor: `client.items` · Source: `password1/apis/items.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.items.create_item

- **Route**: `POST /v1/vaults/{vaultUuid}/items`
- **Auth**: `bearer_auth_1_password_connect_server_activity_api`
- **Server**: `default_1_password_connect_server_activity_api`
- **Signature**: `def create_item(vault_uuid: UUID, body: FullItem | FullItemDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `vault_uuid`, `body`
- **Params**: `vault_uuid` — path `vaultUuid` · `body` — JSON body
- **Returns (parsed)**: `FullItem`
- **Returns (raw)**: `ApiResult[FullItem, CreateItemErrorBody]`
- **Error**: `CreateItemErrorBody` — **Case A (typed)**
- **Error arms**: `Error1PasswordConnectServerActivityApi` [400, 401, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FullItem` | `password1/models/full_item.py` |
| `FullItemDict` | `password1/models/full_item.py` |
| `CreateItemErrorBody` | `password1/errors/create_item_error.py` |
| `Error1PasswordConnectServerActivityApi` | `password1/models/error1_password_connect_server_activity_api.py` |

### client.items.delete_item

- **Route**: `DELETE /v1/vaults/{vaultUuid}/items/{itemUuid}`
- **Auth**: `bearer_auth_1_password_connect_server_activity_api`
- **Server**: `default_1_password_connect_server_activity_api`
- **Signature**: `def delete_item(vault_uuid: UUID, item_uuid: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `vault_uuid`, `item_uuid`
- **Params**: `vault_uuid` — path `vaultUuid` · `item_uuid` — path `itemUuid`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteItemErrorBody]`
- **Error**: `DeleteItemErrorBody` — **Case A (typed)**
- **Error arms**: `Error1PasswordConnectServerActivityApi` [401, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteItemErrorBody` | `password1/errors/delete_item_error.py` |
| `Error1PasswordConnectServerActivityApi` | `password1/models/error1_password_connect_server_activity_api.py` |

### client.items.get_item_by_id

- **Route**: `GET /v1/vaults/{vaultUuid}/items/{itemUuid}`
- **Auth**: `bearer_auth_1_password_connect_server_activity_api`
- **Server**: `default_1_password_connect_server_activity_api`
- **Signature**: `def get_item_by_id(vault_uuid: UUID, item_uuid: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `vault_uuid`, `item_uuid`
- **Params**: `vault_uuid` — path `vaultUuid` · `item_uuid` — path `itemUuid`
- **Returns (parsed)**: `FullItem`
- **Returns (raw)**: `ApiResult[FullItem, GetItemByIdErrorBody]`
- **Error**: `GetItemByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error1PasswordConnectServerActivityApi` [401, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FullItem` | `password1/models/full_item.py` |
| `GetItemByIdErrorBody` | `password1/errors/get_item_by_id_error.py` |
| `Error1PasswordConnectServerActivityApi` | `password1/models/error1_password_connect_server_activity_api.py` |

### client.items.list_items

- **Route**: `GET /v1/vaults/{vaultUuid}/items`
- **Auth**: `bearer_auth_1_password_connect_server_activity_api`
- **Server**: `default_1_password_connect_server_activity_api`
- **Signature**: `def list_items(vault_uuid: UUID, *, filter_: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `vault_uuid`
- **Params**: `vault_uuid` — path `vaultUuid` · `filter_` — query `filter`
- **Returns (parsed)**: `list[Item1PasswordConnectServerItemsApi]`
- **Returns (raw)**: `ApiResult[list[Item1PasswordConnectServerItemsApi], ListItemsErrorBody]`
- **Error**: `ListItemsErrorBody` — **Case A (typed)**
- **Error arms**: `Error1PasswordConnectServerActivityApi` [401, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Item1PasswordConnectServerItemsApi` | `password1/models/item1_password_connect_server_items_api.py` |
| `ListItemsErrorBody` | `password1/errors/list_items_error.py` |
| `Error1PasswordConnectServerActivityApi` | `password1/models/error1_password_connect_server_activity_api.py` |

### client.items.patch_item

- **Route**: `PATCH /v1/vaults/{vaultUuid}/items/{itemUuid}`
- **Auth**: `bearer_auth_1_password_connect_server_activity_api`
- **Server**: `default_1_password_connect_server_activity_api`
- **Signature**: `def patch_item(vault_uuid: UUID, item_uuid: UUID, body: list[JsonPatch | JsonPatchDict], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `vault_uuid`, `item_uuid`, `body`
- **Params**: `vault_uuid` — path `vaultUuid` · `item_uuid` — path `itemUuid` · `body` — JSON body
- **Returns (parsed)**: `FullItem`
- **Returns (raw)**: `ApiResult[FullItem, PatchItemErrorBody]`
- **Error**: `PatchItemErrorBody` — **Case A (typed)**
- **Error arms**: `Error1PasswordConnectServerActivityApi` [400, 401, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `JsonPatch` | `password1/models/json_patch.py` |
| `JsonPatchDict` | `password1/models/json_patch.py` |
| `FullItem` | `password1/models/full_item.py` |
| `PatchItemErrorBody` | `password1/errors/patch_item_error.py` |
| `Error1PasswordConnectServerActivityApi` | `password1/models/error1_password_connect_server_activity_api.py` |

### client.items.replace_item

- **Route**: `PUT /v1/vaults/{vaultUuid}/items/{itemUuid}`
- **Auth**: `bearer_auth_1_password_connect_server_activity_api`
- **Server**: `default_1_password_connect_server_activity_api`
- **Signature**: `def replace_item(vault_uuid: UUID, item_uuid: UUID, body: FullItem | FullItemDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `vault_uuid`, `item_uuid`, `body`
- **Params**: `vault_uuid` — path `vaultUuid` · `item_uuid` — path `itemUuid` · `body` — JSON body
- **Returns (parsed)**: `FullItem`
- **Returns (raw)**: `ApiResult[FullItem, ReplaceItemErrorBody]`
- **Error**: `ReplaceItemErrorBody` — **Case A (typed)**
- **Error arms**: `Error1PasswordConnectServerActivityApi` [400, 401, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FullItem` | `password1/models/full_item.py` |
| `FullItemDict` | `password1/models/full_item.py` |
| `ReplaceItemErrorBody` | `password1/errors/replace_item_error.py` |
| `Error1PasswordConnectServerActivityApi` | `password1/models/error1_password_connect_server_activity_api.py` |

