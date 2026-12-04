<!-- Generated file — do not edit; regenerated with the SDK. -->

# Applications — operations

Accessor: `client.applications` · Source: `password1/apis/applications.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.applications.get_api_apps_v1

- **Route**: `GET /api/apps/v1`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `Apps.Read`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def get_api_apps_v1(*, filter_: str | None = None, q: str | None = None, since: RFC3339DateTime | None = None, until: RFC3339DateTime | None = None, after: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `filter_` — query `filter` · `q` — query · `since` — query · `until` — query · `after` — query · `limit` — query
- **Returns (parsed)**: `CustomerAppPage`
- **Returns (raw)**: `ApiResult[CustomerAppPage, GetApiAppsV1ErrorBody]`
- **Error**: `GetApiAppsV1ErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [400] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `CustomerAppPage` | `password1/models/customer_app_page.py` |
| `GetApiAppsV1ErrorBody` | `password1/errors/get_api_apps_v1_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

### client.applications.get_api_apps_v1_by_app_id

- **Route**: `GET /api/apps/v1/{appId}`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `Apps.Read`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def get_api_apps_v1_by_app_id(app_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`
- **Params**: `app_id` — path `appId`
- **Returns (parsed)**: `App`
- **Returns (raw)**: `ApiResult[App, GetApiAppsV1ByAppIdErrorBody]`
- **Error**: `GetApiAppsV1ByAppIdErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [400, 404] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `App` | `password1/models/app.py` |
| `GetApiAppsV1ByAppIdErrorBody` | `password1/errors/get_api_apps_v1_by_app_id_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

### client.applications.get_api_apps_v1_by_app_id_users

- **Route**: `GET /api/apps/v1/{appId}/users`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `Apps.Users.Read`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def get_api_apps_v1_by_app_id_users(app_id: str, *, filter_: str | None = None, q: str | None = None, since: RFC3339DateTime | None = None, until: RFC3339DateTime | None = None, after: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `app_id`
- **Params**: `app_id` — path `appId` · `filter_` — query `filter` · `q` — query · `since` — query · `until` — query · `after` — query · `limit` — query
- **Returns (parsed)**: `CustomerAppUserPage`
- **Returns (raw)**: `ApiResult[CustomerAppUserPage, GetApiAppsV1ByAppIdUsersErrorBody]`
- **Error**: `GetApiAppsV1ByAppIdUsersErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [400] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `CustomerAppUserPage` | `password1/models/customer_app_user_page.py` |
| `GetApiAppsV1ByAppIdUsersErrorBody` | `password1/errors/get_api_apps_v1_by_app_id_users_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

### client.applications.get_api_apps_v1_categories

- **Route**: `GET /api/apps/v1/categories`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `Apps.Read`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def get_api_apps_v1_categories(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `HierarchicalTag`
- **Returns (raw)**: `ApiResult[HierarchicalTag, GetApiAppsV1CategoriesErrorBody]`
- **Error**: `GetApiAppsV1CategoriesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `HierarchicalTag` | `password1/models/hierarchical_tag.py` |
| `GetApiAppsV1CategoriesErrorBody` | `password1/errors/get_api_apps_v1_categories_error.py` |

### client.applications.get_api_apps_v1_customfields

- **Route**: `GET /api/apps/v1/customfields`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `Apps.Read`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def get_api_apps_v1_customfields(*, filter_: str | None = None, q: str | None = None, since: RFC3339DateTime | None = None, until: RFC3339DateTime | None = None, after: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `filter_` — query `filter` · `q` — query · `since` — query · `until` — query · `after` — query · `limit` — query
- **Returns (parsed)**: `CustomerAppFieldPage`
- **Returns (raw)**: `ApiResult[CustomerAppFieldPage, GetApiAppsV1CustomfieldsErrorBody]`
- **Error**: `GetApiAppsV1CustomfieldsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `CustomerAppFieldPage` | `password1/models/customer_app_field_page.py` |
| `GetApiAppsV1CustomfieldsErrorBody` | `password1/errors/get_api_apps_v1_customfields_error.py` |

### client.applications.patch_api_apps_v1_by_id

- **Route**: `PATCH /api/apps/v1/{id}`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `Apps.Write`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def patch_api_apps_v1_by_id(id_: str, body: AppPatch | AppPatchDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `body`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `App`
- **Returns (raw)**: `ApiResult[App, PatchApiAppsV1ByIdErrorBody]`
- **Error**: `PatchApiAppsV1ByIdErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [400, 404] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `AppPatch` | `password1/models/app_patch.py` |
| `AppPatchDict` | `password1/models/app_patch.py` |
| `App` | `password1/models/app.py` |
| `PatchApiAppsV1ByIdErrorBody` | `password1/errors/patch_api_apps_v1_by_id_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

### client.applications.post_api_apps_v1

- **Route**: `POST /api/apps/v1`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `Apps.Write`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def post_api_apps_v1(body: AppPost | AppPostDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `App`
- **Returns (raw)**: `ApiResult[App, PostApiAppsV1ErrorBody]`
- **Error**: `PostApiAppsV1ErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [400, 409] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `AppPost` | `password1/models/app_post.py` |
| `AppPostDict` | `password1/models/app_post.py` |
| `App` | `password1/models/app.py` |
| `PostApiAppsV1ErrorBody` | `password1/errors/post_api_apps_v1_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

