<!-- Generated file — do not edit; regenerated with the SDK. -->

# People — operations

Accessor: `client.people` · Source: `password1/apis/people.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.people.get_api_people_v1

- **Route**: `GET /api/people/v1`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `People.Read`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def get_api_people_v1(*, filter_: str | None = None, q: str | None = None, since: RFC3339DateTime | None = None, until: RFC3339DateTime | None = None, after: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `filter_` — query `filter` · `q` — query · `since` — query · `until` — query · `after` — query · `limit` — query
- **Returns (parsed)**: `PersonPage`
- **Returns (raw)**: `ApiResult[PersonPage, GetApiPeopleV1ErrorBody]`
- **Error**: `GetApiPeopleV1ErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [400] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `PersonPage` | `password1/models/person_page.py` |
| `GetApiPeopleV1ErrorBody` | `password1/errors/get_api_people_v1_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

### client.people.get_api_people_v1_by_id

- **Route**: `GET /api/people/v1/{id}`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `People.Read`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def get_api_people_v1_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `Person`
- **Returns (raw)**: `ApiResult[Person, GetApiPeopleV1ByIdErrorBody]`
- **Error**: `GetApiPeopleV1ByIdErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [404, 409] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `Person` | `password1/models/person.py` |
| `GetApiPeopleV1ByIdErrorBody` | `password1/errors/get_api_people_v1_by_id_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

### client.people.get_api_people_v1_by_id_apps

- **Route**: `GET /api/people/v1/{id}/apps`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `People.Read`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def get_api_people_v1_by_id_apps(id_: str, *, filter_: str | None = None, q: str | None = None, since: RFC3339DateTime | None = None, until: RFC3339DateTime | None = None, after: str | None = None, limit: int | None = 100, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `filter_` — query `filter` · `q` — query · `since` — query · `until` — query · `after` — query · `limit` — query
- **Returns (parsed)**: `PersonAppPage`
- **Returns (raw)**: `ApiResult[PersonAppPage, GetApiPeopleV1ByIdAppsErrorBody]`
- **Error**: `GetApiPeopleV1ByIdAppsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [400, 404, 409] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `PersonAppPage` | `password1/models/person_app_page.py` |
| `GetApiPeopleV1ByIdAppsErrorBody` | `password1/errors/get_api_people_v1_by_id_apps_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

### client.people.patch_api_people_v1_by_id

- **Route**: `PATCH /api/people/v1/{id}`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `People.Write`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def patch_api_people_v1_by_id(id_: str, *, body: PersonPatch | PersonPatchDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `Person`
- **Returns (raw)**: `ApiResult[Person, PatchApiPeopleV1ByIdErrorBody]`
- **Error**: `PatchApiPeopleV1ByIdErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [400, 404, 409] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `PersonPatch` | `password1/models/person_patch.py` |
| `PersonPatchDict` | `password1/models/person_patch.py` |
| `Person` | `password1/models/person.py` |
| `PatchApiPeopleV1ByIdErrorBody` | `password1/errors/patch_api_people_v1_by_id_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

### client.people.put_api_people_v1_by_id

- **Route**: `PUT /api/people/v1/{id}`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `People.Write`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def put_api_people_v1_by_id(id_: str, *, body: PersonPut | PersonPutDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `Person`
- **Returns (raw)**: `ApiResult[Person, PutApiPeopleV1ByIdErrorBody]`
- **Error**: `PutApiPeopleV1ByIdErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [400, 404, 409] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `PersonPut` | `password1/models/person_put.py` |
| `PersonPutDict` | `password1/models/person_put.py` |
| `Person` | `password1/models/person.py` |
| `PutApiPeopleV1ByIdErrorBody` | `password1/errors/put_api_people_v1_by_id_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

