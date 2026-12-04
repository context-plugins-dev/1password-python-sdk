<!-- Generated file — do not edit; regenerated with the SDK. -->

# Contracts — operations

Accessor: `client.contracts` · Source: `password1/apis/contracts.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.contracts.delete_api_contracts_v1_by_id

- **Route**: `DELETE /api/contracts/v1/{id}`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `Contracts.Write`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def delete_api_contracts_v1_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteApiContractsV1ByIdErrorBody]`
- **Error**: `DeleteApiContractsV1ByIdErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [404] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteApiContractsV1ByIdErrorBody` | `password1/errors/delete_api_contracts_v1_by_id_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

### client.contracts.get_api_contracts_v1

- **Route**: `GET /api/contracts/v1`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `Contracts.Read`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def get_api_contracts_v1(*, filter_: str | None = None, q: str | None = None, since: RFC3339DateTime | None = None, until: RFC3339DateTime | None = None, after: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `filter_` — query `filter` · `q` — query · `since` — query · `until` — query · `after` — query · `limit` — query
- **Returns (parsed)**: `ContractPage`
- **Returns (raw)**: `ApiResult[ContractPage, GetApiContractsV1ErrorBody]`
- **Error**: `GetApiContractsV1ErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [400] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `ContractPage` | `password1/models/contract_page.py` |
| `GetApiContractsV1ErrorBody` | `password1/errors/get_api_contracts_v1_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

### client.contracts.get_api_contracts_v1_by_id

- **Route**: `GET /api/contracts/v1/{id}`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `Contracts.Read`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def get_api_contracts_v1_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Contract`
- **Returns (raw)**: `ApiResult[Contract, GetApiContractsV1ByIdErrorBody]`
- **Error**: `GetApiContractsV1ByIdErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [404] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `Contract` | `password1/models/contract.py` |
| `GetApiContractsV1ByIdErrorBody` | `password1/errors/get_api_contracts_v1_by_id_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

### client.contracts.put_api_contracts_v1

- **Route**: `PUT /api/contracts/v1`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `Contracts.Write`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def put_api_contracts_v1(body: Contract | ContractDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `Contract`
- **Returns (raw)**: `ApiResult[Contract, PutApiContractsV1ErrorBody]`
- **Error**: `PutApiContractsV1ErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [400] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `Contract` | `password1/models/contract.py` |
| `ContractDict` | `password1/models/contract.py` |
| `PutApiContractsV1ErrorBody` | `password1/errors/put_api_contracts_v1_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

