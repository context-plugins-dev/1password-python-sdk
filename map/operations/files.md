<!-- Generated file — do not edit; regenerated with the SDK. -->

# Files — operations

Accessor: `client.files` · Source: `password1/apis/files.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.files.download_file_by_id

- **Route**: `GET /vaults/{vaultUuid}/items/{itemUuid}/files/{fileUuid}/content`
- **Auth**: `connect_token`
- **Server**: `default_1_password_connect_activity_api`
- **Signature**: `def download_file_by_id(vault_uuid: UUID, item_uuid: UUID, file_uuid: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `vault_uuid`, `item_uuid`, `file_uuid`
- **Params**: `vault_uuid` — path `vaultUuid` · `item_uuid` — path `itemUuid` · `file_uuid` — path `fileUuid`
- **Returns (parsed)**: `FileResponse`
- **Returns (raw)**: `ApiResult[FileResponse, DownloadFileByIdErrorBody]`
- **Error**: `DownloadFileByIdErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DownloadFileByIdErrorBody` | `password1/errors/download_file_by_id_error.py` |
| `ErrorResponse` | `password1/models/error_response.py` |

### client.files.get_details_of_file_by_id

- **Route**: `GET /vaults/{vaultUuid}/items/{itemUuid}/files/{fileUuid}`
- **Auth**: `connect_token`
- **Server**: `default_1_password_connect_activity_api`
- **Signature**: `def get_details_of_file_by_id(vault_uuid: UUID, item_uuid: UUID, file_uuid: UUID, *, inline_files: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `vault_uuid`, `item_uuid`, `file_uuid`
- **Params**: `vault_uuid` — path `vaultUuid` · `item_uuid` — path `itemUuid` · `file_uuid` — path `fileUuid` · `inline_files` — query
- **Returns (parsed)**: `File`
- **Returns (raw)**: `ApiResult[File, GetDetailsOfFileByIdErrorBody]`
- **Error**: `GetDetailsOfFileByIdErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 403, 404, 413] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `File` | `password1/models/file.py` |
| `GetDetailsOfFileByIdErrorBody` | `password1/errors/get_details_of_file_by_id_error.py` |
| `ErrorResponse` | `password1/models/error_response.py` |

### client.files.get_item_files

- **Route**: `GET /vaults/{vaultUuid}/items/{itemUuid}/files`
- **Auth**: `connect_token`
- **Server**: `default_1_password_connect_activity_api`
- **Signature**: `def get_item_files(vault_uuid: UUID, item_uuid: UUID, *, inline_files: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `vault_uuid`, `item_uuid`
- **Params**: `vault_uuid` — path `vaultUuid` · `item_uuid` — path `itemUuid` · `inline_files` — query
- **Returns (parsed)**: `list[File]`
- **Returns (raw)**: `ApiResult[list[File], GetItemFilesErrorBody]`
- **Error**: `GetItemFilesErrorBody` — **Case A (typed)**
- **Error arms**: `ErrorResponse` [401, 404, 413] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `File` | `password1/models/file.py` |
| `GetItemFilesErrorBody` | `password1/errors/get_item_files_error.py` |
| `ErrorResponse` | `password1/models/error_response.py` |

### client.files.get_file_by_id

- **Route**: `GET /v1/vaults/{vaultUuid}/items/{itemUuid}/files/{fileUuid}`
- **Server**: `default_1_password_connect_activity_api`
- **Signature**: `def get_file_by_id(vault_uuid: UUID, item_uuid: UUID, file_uuid: UUID, *, inline_files: bool | None = False, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `vault_uuid`, `item_uuid`, `file_uuid`
- **Params**: `vault_uuid` — path `vaultUuid` · `item_uuid` — path `itemUuid` · `file_uuid` — path `fileUuid` · `inline_files` — query
- **Returns (parsed)**: `File`
- **Returns (raw)**: `ApiResult[File, GetFileByIdErrorBody]`
- **Error**: `GetFileByIdErrorBody` — **Case A (typed)**
- **Error arms**: `Error1PasswordConnectActivityApi` [401, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `File` | `password1/models/file.py` |
| `GetFileByIdErrorBody` | `password1/errors/get_file_by_id_error.py` |
| `Error1PasswordConnectActivityApi` | `password1/models/error1_password_connect_activity_api.py` |

### client.files.get_file_content

- **Route**: `GET /v1/vaults/{vaultUuid}/items/{itemUuid}/files/{fileUuid}/content`
- **Server**: `default_1_password_connect_activity_api`
- **Signature**: `def get_file_content(vault_uuid: UUID, item_uuid: UUID, file_uuid: UUID, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `vault_uuid`, `item_uuid`, `file_uuid`
- **Params**: `vault_uuid` — path `vaultUuid` · `item_uuid` — path `itemUuid` · `file_uuid` — path `fileUuid`
- **Returns (parsed)**: `FileResponse`
- **Returns (raw)**: `ApiResult[FileResponse, GetFileContentErrorBody]`
- **Error**: `GetFileContentErrorBody` — **Case A (typed)**
- **Error arms**: `Error1PasswordConnectActivityApi` [401, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetFileContentErrorBody` | `password1/errors/get_file_content_error.py` |
| `Error1PasswordConnectActivityApi` | `password1/models/error1_password_connect_activity_api.py` |

### client.files.list_files

- **Route**: `GET /v1/vaults/{vaultUuid}/items/{itemUuid}/files`
- **Server**: `default_1_password_connect_activity_api`
- **Signature**: `def list_files(vault_uuid: UUID, item_uuid: UUID, *, inline_files: bool | None = False, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `vault_uuid`, `item_uuid`
- **Params**: `vault_uuid` — path `vaultUuid` · `item_uuid` — path `itemUuid` · `inline_files` — query
- **Returns (parsed)**: `list[File]`
- **Returns (raw)**: `ApiResult[list[File], ListFilesErrorBody]`
- **Error**: `ListFilesErrorBody` — **Case A (typed)**
- **Error arms**: `Error1PasswordConnectActivityApi` [401, 404] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `File` | `password1/models/file.py` |
| `ListFilesErrorBody` | `password1/errors/list_files_error.py` |
| `Error1PasswordConnectActivityApi` | `password1/models/error1_password_connect_activity_api.py` |

