<!-- Generated file — do not edit; regenerated with the SDK. -->

# Devices — operations

Accessor: `client.devices` · Source: `password1/apis/devices.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.devices.delete_api_assets_v1_by_id

- **Route**: `DELETE /api/assets/v1/{id}`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `Assets.Write`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def delete_api_assets_v1_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteApiAssetsV1ByIdErrorBody]`
- **Error**: `DeleteApiAssetsV1ByIdErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [404] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteApiAssetsV1ByIdErrorBody` | `password1/errors/delete_api_assets_v1_by_id_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

### client.devices.get_api_assets_v1

- **Route**: `GET /api/assets/v1`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `Assets.Read`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def get_api_assets_v1(*, filter_: str | None = None, q: str | None = None, since: RFC3339DateTime | None = None, until: RFC3339DateTime | None = None, after: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `filter_` — query `filter` · `q` — query · `since` — query · `until` — query · `after` — query · `limit` — query
- **Returns (parsed)**: `DevicePage`
- **Returns (raw)**: `ApiResult[DevicePage, GetApiAssetsV1ErrorBody]`
- **Error**: `GetApiAssetsV1ErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [400] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `DevicePage` | `password1/models/device_page.py` |
| `GetApiAssetsV1ErrorBody` | `password1/errors/get_api_assets_v1_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

### client.devices.get_api_assets_v1_by_id

- **Route**: `GET /api/assets/v1/{id}`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `Assets.Read`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def get_api_assets_v1_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Device`
- **Returns (raw)**: `ApiResult[Device, GetApiAssetsV1ByIdErrorBody]`
- **Error**: `GetApiAssetsV1ByIdErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [404] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `Device` | `password1/models/device.py` |
| `GetApiAssetsV1ByIdErrorBody` | `password1/errors/get_api_assets_v1_by_id_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

### client.devices.get_api_assets_v1_customfields

- **Route**: `GET /api/assets/v1/customfields`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `Assets.Read`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def get_api_assets_v1_customfields(*, filter_: str | None = None, q: str | None = None, since: RFC3339DateTime | None = None, until: RFC3339DateTime | None = None, after: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `filter_` — query `filter` · `q` — query · `since` — query · `until` — query · `after` — query · `limit` — query
- **Returns (parsed)**: `DeviceCustomFieldPage`
- **Returns (raw)**: `ApiResult[DeviceCustomFieldPage, GetApiAssetsV1CustomfieldsErrorBody]`
- **Error**: `GetApiAssetsV1CustomfieldsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `DeviceCustomFieldPage` | `password1/models/device_custom_field_page.py` |
| `GetApiAssetsV1CustomfieldsErrorBody` | `password1/errors/get_api_assets_v1_customfields_error.py` |

### client.devices.patch_api_assets_v1_by_id

- **Route**: `PATCH /api/assets/v1/{id}`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `Assets.Write`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def patch_api_assets_v1_by_id(id_: str, body: DevicePatch | DevicePatchDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `Device`
- **Returns (raw)**: `ApiResult[Device, PatchApiAssetsV1ByIdErrorBody]`
- **Error**: `PatchApiAssetsV1ByIdErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [400, 404] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `DevicePatch` | `password1/models/device_patch.py` |
| `DevicePatchDict` | `password1/models/device_patch.py` |
| `Device` | `password1/models/device.py` |
| `PatchApiAssetsV1ByIdErrorBody` | `password1/errors/patch_api_assets_v1_by_id_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

### client.devices.put_api_assets_v1_by_id

- **Route**: `PUT /api/assets/v1/{id}`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `Assets.Write`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def put_api_assets_v1_by_id(id_: str, body: Device | DeviceDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `Device`
- **Returns (raw)**: `ApiResult[Device, PutApiAssetsV1ByIdErrorBody]`
- **Error**: `PutApiAssetsV1ByIdErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [400, 404] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `Device` | `password1/models/device.py` |
| `DeviceDict` | `password1/models/device.py` |
| `PutApiAssetsV1ByIdErrorBody` | `password1/errors/put_api_assets_v1_by_id_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

