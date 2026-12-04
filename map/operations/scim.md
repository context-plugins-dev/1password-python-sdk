<!-- Generated file — do not edit; regenerated with the SDK. -->

# Scim — operations

Accessor: `client.scim` · Source: `password1/apis/scim.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.scim.delete_api_scim_v2_users_by_user_id

- **Route**: `DELETE /api/scim/v2/Users/{userId}`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `Users.Write`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def delete_api_scim_v2_users_by_user_id(user_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `user_id`
- **Params**: `user_id` — path `userId`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteApiScimV2UsersByUserIdErrorBody]`
- **Error**: `DeleteApiScimV2UsersByUserIdErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [400, 404] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteApiScimV2UsersByUserIdErrorBody` | `password1/errors/delete_api_scim_v2_users_by_user_id_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

### client.scim.get_api_scim_v2_resource_types

- **Route**: `GET /api/scim/v2/ResourceTypes`
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def get_api_scim_v2_resource_types(*, filter_: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `filter_` — query `filter`
- **Returns (parsed)**: `ScimResourceTypeScimListResponse`
- **Returns (raw)**: `ApiResult[ScimResourceTypeScimListResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ScimResourceTypeScimListResponse` | `password1/models/scim_resource_type_scim_list_response.py` |

### client.scim.get_api_scim_v2_resource_types_user

- **Route**: `GET /api/scim/v2/ResourceTypes/User`
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def get_api_scim_v2_resource_types_user(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ScimResourceType`
- **Returns (raw)**: `ApiResult[ScimResourceType, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ScimResourceType` | `password1/models/scim_resource_type.py` |

### client.scim.get_api_scim_v2_users

- **Route**: `GET /api/scim/v2/Users`
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def get_api_scim_v2_users(*, start_index: int | None = 0, count: int | None = None, filter_: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `start_index` — query `startIndex` · `count` — query · `filter_` — query `filter`
- **Returns (parsed)**: `ScimUserScimListResponse`
- **Returns (raw)**: `ApiResult[ScimUserScimListResponse, GetApiScimV2UsersErrorBody]`
- **Error**: `GetApiScimV2UsersErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ScimUserScimListResponse` | `password1/models/scim_user_scim_list_response.py` |
| `GetApiScimV2UsersErrorBody` | `password1/errors/get_api_scim_v2_users_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

### client.scim.get_api_scim_v2_users_by_user_id

- **Route**: `GET /api/scim/v2/Users/{userId}`
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def get_api_scim_v2_users_by_user_id(user_id: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `user_id`
- **Params**: `user_id` — path `userId`
- **Returns (parsed)**: `ScimUser`
- **Returns (raw)**: `ApiResult[ScimUser, GetApiScimV2UsersByUserIdErrorBody]`
- **Error**: `GetApiScimV2UsersByUserIdErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ScimUser` | `password1/models/scim_user.py` |
| `GetApiScimV2UsersByUserIdErrorBody` | `password1/errors/get_api_scim_v2_users_by_user_id_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

### client.scim.patch_api_scim_v2_users_by_user_id

- **Route**: `PATCH /api/scim/v2/Users/{userId}`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `Users.Write`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def patch_api_scim_v2_users_by_user_id(user_id: UUID, body: ScimPatch | ScimPatchDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `user_id`, `body`
- **Params**: `user_id` — path `userId` · `body` — JSON body
- **Returns (parsed)**: `ScimUser`
- **Returns (raw)**: `ApiResult[ScimUser, PatchApiScimV2UsersByUserIdErrorBody]`
- **Error**: `PatchApiScimV2UsersByUserIdErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [400, 404] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `ScimPatch` | `password1/models/scim_patch.py` |
| `ScimPatchDict` | `password1/models/scim_patch.py` |
| `ScimUser` | `password1/models/scim_user.py` |
| `PatchApiScimV2UsersByUserIdErrorBody` | `password1/errors/patch_api_scim_v2_users_by_user_id_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

### client.scim.post_api_scim_v2_users

- **Route**: `POST /api/scim/v2/Users`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `Users.Write`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def post_api_scim_v2_users(body: ScimUser | ScimUserDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ScimUser`
- **Returns (raw)**: `ApiResult[ScimUser, PostApiScimV2UsersErrorBody]`
- **Error**: `PostApiScimV2UsersErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [400, 409] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `ScimUser` | `password1/models/scim_user.py` |
| `ScimUserDict` | `password1/models/scim_user.py` |
| `PostApiScimV2UsersErrorBody` | `password1/errors/post_api_scim_v2_users_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

### client.scim.put_api_scim_v2_users_by_user_id

- **Route**: `PUT /api/scim/v2/Users/{userId}`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `Users.Write`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def put_api_scim_v2_users_by_user_id(user_id: UUID, body: ScimUser | ScimUserDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `user_id`, `body`
- **Params**: `user_id` — path `userId` · `body` — JSON body
- **Returns (parsed)**: `ScimUser`
- **Returns (raw)**: `ApiResult[ScimUser, PutApiScimV2UsersByUserIdErrorBody]`
- **Error**: `PutApiScimV2UsersByUserIdErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [400, 404, 409] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `ScimUser` | `password1/models/scim_user.py` |
| `ScimUserDict` | `password1/models/scim_user.py` |
| `PutApiScimV2UsersByUserIdErrorBody` | `password1/errors/put_api_scim_v2_users_by_user_id_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

