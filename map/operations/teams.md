<!-- Generated file — do not edit; regenerated with the SDK. -->

# Teams — operations

Accessor: `client.teams` · Source: `password1/apis/teams.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.teams.delete_api_people_v1_teams_by_id

- **Route**: `DELETE /api/people/v1/teams/{id}`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `People.Write`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def delete_api_people_v1_teams_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteApiPeopleV1TeamsByIdErrorBody]`
- **Error**: `DeleteApiPeopleV1TeamsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [400, 404] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteApiPeopleV1TeamsByIdErrorBody` | `password1/errors/delete_api_people_v1_teams_by_id_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

### client.teams.get_api_people_v1_teams_by_id

- **Route**: `GET /api/people/v1/teams/{id}`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `People.Read`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def get_api_people_v1_teams_by_id(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `TeamListItem`
- **Returns (raw)**: `ApiResult[TeamListItem, GetApiPeopleV1TeamsByIdErrorBody]`
- **Error**: `GetApiPeopleV1TeamsByIdErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [400, 404] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `TeamListItem` | `password1/models/team_list_item.py` |
| `GetApiPeopleV1TeamsByIdErrorBody` | `password1/errors/get_api_people_v1_teams_by_id_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

### client.teams.get_api_people_v1_teams_list

- **Route**: `GET /api/people/v1/teams/list`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `People.Read`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def get_api_people_v1_teams_list(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[TeamListItem]`
- **Returns (raw)**: `ApiResult[list[TeamListItem], GetApiPeopleV1TeamsListErrorBody]`
- **Error**: `GetApiPeopleV1TeamsListErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `TeamListItem` | `password1/models/team_list_item.py` |
| `GetApiPeopleV1TeamsListErrorBody` | `password1/errors/get_api_people_v1_teams_list_error.py` |

### client.teams.get_api_people_v1_teams_tree

- **Route**: `GET /api/people/v1/teams/tree`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `People.Read`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def get_api_people_v1_teams_tree(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[TeamTree]`
- **Returns (raw)**: `ApiResult[list[TeamTree], GetApiPeopleV1TeamsTreeErrorBody]`
- **Error**: `GetApiPeopleV1TeamsTreeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `TeamTree` | `password1/models/team_tree.py` |
| `GetApiPeopleV1TeamsTreeErrorBody` | `password1/errors/get_api_people_v1_teams_tree_error.py` |

### client.teams.put_api_people_v1_teams

- **Route**: `PUT /api/people/v1/teams`
- **Auth**: `oauth2_authorization_code` OR `oauth2_client_credentials` (scopes: `People.Write`)
- **Server**: `default_saa_s_manager_applications_api`
- **Signature**: `def put_api_people_v1_teams(*, body: TeamListItem | TeamListItemDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `TeamListItem`
- **Returns (raw)**: `ApiResult[TeamListItem, PutApiPeopleV1TeamsErrorBody]`
- **Error**: `PutApiPeopleV1TeamsErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorSaaSManagerApplicationsApi` [400, 404] · `RawError` [401, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `TeamListItem` | `password1/models/team_list_item.py` |
| `TeamListItemDict` | `password1/models/team_list_item.py` |
| `PutApiPeopleV1TeamsErrorBody` | `password1/errors/put_api_people_v1_teams_error.py` |
| `ErrorSaaSManagerApplicationsApi` | `password1/models/error_saa_s_manager_applications_api.py` |

