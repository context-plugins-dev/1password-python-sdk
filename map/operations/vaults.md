<!-- Generated file — do not edit; regenerated with the SDK. -->

# Vaults — operations

Accessor: `client.vaults` · Source: `password1/apis/vaults.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.vaults.get_vault_by_id1

- **Route**: `GET /vaults/{vaultUuid}`
- **Auth**: `connect_token`
- **Server**: `secondary_1_password_connect_health_api`
- **Signature**: `def get_vault_by_id1(vault_uuid: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `vault_uuid`
- **Params**: `vault_uuid` — path `vaultUuid`
- **Returns (parsed)**: `Vault1PasswordConnectServerVaultsApi`
- **Returns (raw)**: `ApiResult[Vault1PasswordConnectServerVaultsApi, GetVaultById1ErrorBody]`
- **Error**: `GetVaultById1ErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 403, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Vault1PasswordConnectServerVaultsApi` | `password1/models/vault1_password_connect_server_vaults_api.py` |
| `GetVaultById1ErrorBody` | `password1/errors/get_vault_by_id1_error.py` |
| `ErrorResponse` | `password1/models/error_response.py` |

### client.vaults.get_vaults

- **Route**: `GET /vaults`
- **Auth**: `connect_token`
- **Server**: `secondary_1_password_connect_health_api`
- **Signature**: `def get_vaults(*, filter_: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `filter_` — query `filter`
- **Returns (parsed)**: `list[Vault1PasswordConnectServerVaultsApi]`
- **Returns (raw)**: `ApiResult[list[Vault1PasswordConnectServerVaultsApi], GetVaultsErrorBody]`
- **Error**: `GetVaultsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Vault1PasswordConnectServerVaultsApi` | `password1/models/vault1_password_connect_server_vaults_api.py` |
| `GetVaultsErrorBody` | `password1/errors/get_vaults_error.py` |
| `ErrorResponse` | `password1/models/error_response.py` |

### client.vaults.get_vault_by_id

- **Route**: `GET /v1/vaults/{vaultUuid}`
- **Auth**: `connect_token`
- **Server**: `secondary_1_password_connect_health_api`
- **Signature**: `def get_vault_by_id(vault_uuid: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `vault_uuid`
- **Params**: `vault_uuid` — path `vaultUuid`
- **Returns (parsed)**: `Vault1PasswordConnectServerVaultsApi`
- **Returns (raw)**: `ApiResult[Vault1PasswordConnectServerVaultsApi, GetVaultByIdErrorBody]`
- **Error**: `GetVaultByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error1PasswordConnectActivityApi` [401, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Vault1PasswordConnectServerVaultsApi` | `password1/models/vault1_password_connect_server_vaults_api.py` |
| `GetVaultByIdErrorBody` | `password1/errors/get_vault_by_id_error.py` |
| `Error1PasswordConnectActivityApi` | `password1/models/error1_password_connect_activity_api.py` |

### client.vaults.list_vaults

- **Route**: `GET /v1/vaults`
- **Auth**: `connect_token`
- **Server**: `secondary_1_password_connect_health_api`
- **Signature**: `def list_vaults(*, filter_: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `filter_` — query `filter`
- **Returns (parsed)**: `list[Vault1PasswordConnectServerVaultsApi]`
- **Returns (raw)**: `ApiResult[list[Vault1PasswordConnectServerVaultsApi], ListVaultsErrorBody]`
- **Error**: `ListVaultsErrorBody` — **Case A (typed)**
- **Error arms**: `Error1PasswordConnectActivityApi` [401] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `Vault1PasswordConnectServerVaultsApi` | `password1/models/vault1_password_connect_server_vaults_api.py` |
| `ListVaultsErrorBody` | `password1/errors/list_vaults_error.py` |
| `Error1PasswordConnectActivityApi` | `password1/models/error1_password_connect_activity_api.py` |

