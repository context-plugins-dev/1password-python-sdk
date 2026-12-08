from __future__ import annotations

from uuid import UUID

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncFileResponse,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    FileResponse,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_file_decoder,
    async_json_decoder,
    file_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.download_file_by_id_error import DownloadFileByIdErrorBody, download_file_by_id_error_mapper
from ..errors.get_details_of_file_by_id_error import (
    GetDetailsOfFileByIdErrorBody,
    get_details_of_file_by_id_error_mapper,
)
from ..errors.get_file_by_id_error import GetFileByIdErrorBody, get_file_by_id_error_mapper
from ..errors.get_file_content_error import GetFileContentErrorBody, get_file_content_error_mapper
from ..errors.get_item_files_error import GetItemFilesErrorBody, get_item_files_error_mapper
from ..errors.list_files_error import ListFilesErrorBody, list_files_error_mapper
from ..models.file import File
from ..server.server import Server


class Files:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FilesWithRawResponse(client, server, auth)

    def download_file_by_id(
        self, vault_uuid: UUID, item_uuid: UUID, file_uuid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> FileResponse:
        """Send a ``GET`` request.

        Args:
            vault_uuid: The UUID of the Vault the item is in
            item_uuid: The UUID of the Item the File is in
            file_uuid: UUID of the file to get content from
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: Invalid or missing token File not found ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.download_file_by_id(
                vault_uuid, item_uuid, file_uuid, request_options=request_options
            ),
        )

    def get_details_of_file_by_id(
        self,
        vault_uuid: UUID,
        item_uuid: UUID,
        file_uuid: UUID,
        *,
        inline_files: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> File:
        """Send a ``GET`` request.

        Args:
            vault_uuid: The UUID of the Vault to fetch Item from
            item_uuid: The UUID of the Item to fetch File from
            file_uuid: The UUID of the File to fetch
            inline_files: Tells server to return the base64-encoded file contents in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Invalid or missing token Unauthorized access File not found File content too large to display
                ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_details_of_file_by_id(
                vault_uuid, item_uuid, file_uuid, inline_files=inline_files, request_options=request_options
            ),
        )

    def get_item_files(
        self,
        vault_uuid: UUID,
        item_uuid: UUID,
        *,
        inline_files: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[File]:
        """Send a ``GET`` request.

        Args:
            vault_uuid: The UUID of the Vault to fetch Items from
            item_uuid: The UUID of the Item to fetch files from
            inline_files: Tells server to return the base64-encoded file contents in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Invalid or missing token Item not found File content too large to display ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_item_files(
                vault_uuid, item_uuid, inline_files=inline_files, request_options=request_options
            ),
        )

    def get_file_by_id(
        self,
        vault_uuid: UUID,
        item_uuid: UUID,
        file_uuid: UUID,
        *,
        inline_files: bool | None = False,
        request_options: RequestOptionsOrDict | None = None,
    ) -> File:
        """Returns the metadata for a specific file attached to an item within the specified vault.

        Args:
            vault_uuid: The UUID of the vault.
            item_uuid: The UUID of the item.
            file_uuid: The UUID of the file.
            inline_files: When set to true, file content is included inline in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully retrieved file details

        Raises:
            ApiError: Authentication credentials are missing or invalid The requested resource was not found ``error``
                is ``Error1PasswordConnectActivityApi | RawError``."""
        return unwrap(
            self._with_raw_response.get_file_by_id(
                vault_uuid, item_uuid, file_uuid, inline_files=inline_files, request_options=request_options
            ),
        )

    def get_file_content(
        self, vault_uuid: UUID, item_uuid: UUID, file_uuid: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> FileResponse:
        """Returns the raw content of a specific file attached to an item within the specified vault. The response is
        the binary file content.

        Args:
            vault_uuid: The UUID of the vault.
            item_uuid: The UUID of the item.
            file_uuid: The UUID of the file.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully retrieved file content

        Raises:
            ApiError: Authentication credentials are missing or invalid The requested resource was not found ``error``
                is ``Error1PasswordConnectActivityApi | RawError``."""
        return unwrap(
            self._with_raw_response.get_file_content(vault_uuid, item_uuid, file_uuid, request_options=request_options)
        )

    def list_files(
        self,
        vault_uuid: UUID,
        item_uuid: UUID,
        *,
        inline_files: bool | None = False,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[File]:
        """Returns a list of all files attached to the specified item within the given vault. Each file entry includes
        its unique identifier, name, size, and content path.

        Args:
            vault_uuid: The UUID of the vault.
            item_uuid: The UUID of the item.
            inline_files: When set to true, file content is included inline in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully retrieved files

        Raises:
            ApiError: Authentication credentials are missing or invalid The requested resource was not found ``error``
                is ``Error1PasswordConnectActivityApi | RawError``."""
        return unwrap(
            self._with_raw_response.list_files(
                vault_uuid, item_uuid, inline_files=inline_files, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> FilesWithRawResponse:
        return self._with_raw_response


class AsyncFiles:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFilesWithRawResponse(client, server, auth)

    async def download_file_by_id(
        self,
        vault_uuid: UUID,
        item_uuid: UUID,
        file_uuid: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AsyncFileResponse:
        """Send a ``GET`` request.

        Args:
            vault_uuid: The UUID of the Vault the item is in
            item_uuid: The UUID of the Item the File is in
            file_uuid: UUID of the file to get content from
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: Invalid or missing token File not found ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.download_file_by_id(
                vault_uuid, item_uuid, file_uuid, request_options=request_options
            ),
        )

    async def get_details_of_file_by_id(
        self,
        vault_uuid: UUID,
        item_uuid: UUID,
        file_uuid: UUID,
        *,
        inline_files: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> File:
        """Send a ``GET`` request.

        Args:
            vault_uuid: The UUID of the Vault to fetch Item from
            item_uuid: The UUID of the Item to fetch File from
            file_uuid: The UUID of the File to fetch
            inline_files: Tells server to return the base64-encoded file contents in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Invalid or missing token Unauthorized access File not found File content too large to display
                ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_details_of_file_by_id(
                vault_uuid, item_uuid, file_uuid, inline_files=inline_files, request_options=request_options
            ),
        )

    async def get_item_files(
        self,
        vault_uuid: UUID,
        item_uuid: UUID,
        *,
        inline_files: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[File]:
        """Send a ``GET`` request.

        Args:
            vault_uuid: The UUID of the Vault to fetch Items from
            item_uuid: The UUID of the Item to fetch files from
            inline_files: Tells server to return the base64-encoded file contents in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Invalid or missing token Item not found File content too large to display ``error`` is
                ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_item_files(
                vault_uuid, item_uuid, inline_files=inline_files, request_options=request_options
            ),
        )

    async def get_file_by_id(
        self,
        vault_uuid: UUID,
        item_uuid: UUID,
        file_uuid: UUID,
        *,
        inline_files: bool | None = False,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> File:
        """Returns the metadata for a specific file attached to an item within the specified vault.

        Args:
            vault_uuid: The UUID of the vault.
            item_uuid: The UUID of the item.
            file_uuid: The UUID of the file.
            inline_files: When set to true, file content is included inline in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully retrieved file details

        Raises:
            ApiError: Authentication credentials are missing or invalid The requested resource was not found ``error``
                is ``Error1PasswordConnectActivityApi | RawError``."""
        return unwrap(
            await self._with_raw_response.get_file_by_id(
                vault_uuid, item_uuid, file_uuid, inline_files=inline_files, request_options=request_options
            ),
        )

    async def get_file_content(
        self,
        vault_uuid: UUID,
        item_uuid: UUID,
        file_uuid: UUID,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AsyncFileResponse:
        """Returns the raw content of a specific file attached to an item within the specified vault. The response is
        the binary file content.

        Args:
            vault_uuid: The UUID of the vault.
            item_uuid: The UUID of the item.
            file_uuid: The UUID of the file.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully retrieved file content

        Raises:
            ApiError: Authentication credentials are missing or invalid The requested resource was not found ``error``
                is ``Error1PasswordConnectActivityApi | RawError``."""
        return unwrap(
            await self._with_raw_response.get_file_content(
                vault_uuid, item_uuid, file_uuid, request_options=request_options
            ),
        )

    async def list_files(
        self,
        vault_uuid: UUID,
        item_uuid: UUID,
        *,
        inline_files: bool | None = False,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[File]:
        """Returns a list of all files attached to the specified item within the given vault. Each file entry includes
        its unique identifier, name, size, and content path.

        Args:
            vault_uuid: The UUID of the vault.
            item_uuid: The UUID of the item.
            inline_files: When set to true, file content is included inline in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully retrieved files

        Raises:
            ApiError: Authentication credentials are missing or invalid The requested resource was not found ``error``
                is ``Error1PasswordConnectActivityApi | RawError``."""
        return unwrap(
            await self._with_raw_response.list_files(
                vault_uuid, item_uuid, inline_files=inline_files, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncFilesWithRawResponse:
        return self._with_raw_response


class FilesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def download_file_by_id(
        self, vault_uuid: UUID, item_uuid: UUID, file_uuid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FileResponse, DownloadFileByIdErrorBody]:
        """Send a ``GET`` request.

        Args:
            vault_uuid: The UUID of the Vault the item is in
            item_uuid: The UUID of the Item the File is in
            file_uuid: UUID of the file to get content from
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the body unread or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_1_password_connect_activity_api(
                "/vaults/{vaultUuid}/items/{itemUuid}/files/{fileUuid}/content"
            ),
            path_params=[
                param[UUID]("vaultUuid", vault_uuid),
                param[UUID]("itemUuid", item_uuid),
                param[str]("fileUuid", file_uuid),
            ],
            auth_scheme=self._auth.connect_token,
            decoder=file_decoder,
            error_mapper=download_file_by_id_error_mapper,
            request_options=request_options,
        )

    def get_details_of_file_by_id(
        self,
        vault_uuid: UUID,
        item_uuid: UUID,
        file_uuid: UUID,
        *,
        inline_files: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[File, GetDetailsOfFileByIdErrorBody]:
        """Send a ``GET`` request.

        Args:
            vault_uuid: The UUID of the Vault to fetch Item from
            item_uuid: The UUID of the Item to fetch File from
            file_uuid: The UUID of the File to fetch
            inline_files: Tells server to return the base64-encoded file contents in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_1_password_connect_activity_api(
                "/vaults/{vaultUuid}/items/{itemUuid}/files/{fileUuid}"
            ),
            path_params=[
                param[UUID]("vaultUuid", vault_uuid),
                param[UUID]("itemUuid", item_uuid),
                param[UUID]("fileUuid", file_uuid),
            ],
            query_params=[param[bool | None]("inline_files", inline_files)],
            auth_scheme=self._auth.connect_token,
            decoder=json_decoder[File],
            error_mapper=get_details_of_file_by_id_error_mapper,
            request_options=request_options,
        )

    def get_item_files(
        self,
        vault_uuid: UUID,
        item_uuid: UUID,
        *,
        inline_files: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[File], GetItemFilesErrorBody]:
        """Send a ``GET`` request.

        Args:
            vault_uuid: The UUID of the Vault to fetch Items from
            item_uuid: The UUID of the Item to fetch files from
            inline_files: Tells server to return the base64-encoded file contents in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_1_password_connect_activity_api(
                "/vaults/{vaultUuid}/items/{itemUuid}/files"
            ),
            path_params=[param[UUID]("vaultUuid", vault_uuid), param[UUID]("itemUuid", item_uuid)],
            query_params=[param[bool | None]("inline_files", inline_files)],
            auth_scheme=self._auth.connect_token,
            decoder=json_decoder[list[File]],
            error_mapper=get_item_files_error_mapper,
            request_options=request_options,
        )

    def get_file_by_id(
        self,
        vault_uuid: UUID,
        item_uuid: UUID,
        file_uuid: UUID,
        *,
        inline_files: bool | None = False,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[File, GetFileByIdErrorBody]:
        """Returns the metadata for a specific file attached to an item within the specified vault.

        Args:
            vault_uuid: The UUID of the vault.
            item_uuid: The UUID of the item.
            file_uuid: The UUID of the file.
            inline_files: When set to true, file content is included inline in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_1_password_connect_activity_api(
                "/v1/vaults/{vaultUuid}/items/{itemUuid}/files/{fileUuid}"
            ),
            path_params=[
                param[UUID]("vaultUuid", vault_uuid),
                param[UUID]("itemUuid", item_uuid),
                param[UUID]("fileUuid", file_uuid),
            ],
            query_params=[param[bool | None]("inline_files", inline_files)],
            decoder=json_decoder[File],
            error_mapper=get_file_by_id_error_mapper,
            request_options=request_options,
        )

    def get_file_content(
        self, vault_uuid: UUID, item_uuid: UUID, file_uuid: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FileResponse, GetFileContentErrorBody]:
        """Returns the raw content of a specific file attached to an item within the specified vault. The response is
        the binary file content.

        Args:
            vault_uuid: The UUID of the vault.
            item_uuid: The UUID of the item.
            file_uuid: The UUID of the file.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the body unread or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_1_password_connect_activity_api(
                "/v1/vaults/{vaultUuid}/items/{itemUuid}/files/{fileUuid}/content"
            ),
            path_params=[
                param[UUID]("vaultUuid", vault_uuid),
                param[UUID]("itemUuid", item_uuid),
                param[UUID]("fileUuid", file_uuid),
            ],
            decoder=file_decoder,
            error_mapper=get_file_content_error_mapper,
            request_options=request_options,
        )

    def list_files(
        self,
        vault_uuid: UUID,
        item_uuid: UUID,
        *,
        inline_files: bool | None = False,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[File], ListFilesErrorBody]:
        """Returns a list of all files attached to the specified item within the given vault. Each file entry includes
        its unique identifier, name, size, and content path.

        Args:
            vault_uuid: The UUID of the vault.
            item_uuid: The UUID of the item.
            inline_files: When set to true, file content is included inline in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_1_password_connect_activity_api(
                "/v1/vaults/{vaultUuid}/items/{itemUuid}/files"
            ),
            path_params=[param[UUID]("vaultUuid", vault_uuid), param[UUID]("itemUuid", item_uuid)],
            query_params=[param[bool | None]("inline_files", inline_files)],
            decoder=json_decoder[list[File]],
            error_mapper=list_files_error_mapper,
            request_options=request_options,
        )


class AsyncFilesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def download_file_by_id(
        self,
        vault_uuid: UUID,
        item_uuid: UUID,
        file_uuid: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AsyncFileResponse, DownloadFileByIdErrorBody]:
        """Send a ``GET`` request.

        Args:
            vault_uuid: The UUID of the Vault the item is in
            item_uuid: The UUID of the Item the File is in
            file_uuid: UUID of the file to get content from
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the body unread or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_1_password_connect_activity_api(
                "/vaults/{vaultUuid}/items/{itemUuid}/files/{fileUuid}/content"
            ),
            path_params=[
                param[UUID]("vaultUuid", vault_uuid),
                param[UUID]("itemUuid", item_uuid),
                param[str]("fileUuid", file_uuid),
            ],
            auth_scheme=self._auth.connect_token,
            decoder=async_file_decoder,
            error_mapper=download_file_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_details_of_file_by_id(
        self,
        vault_uuid: UUID,
        item_uuid: UUID,
        file_uuid: UUID,
        *,
        inline_files: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[File, GetDetailsOfFileByIdErrorBody]:
        """Send a ``GET`` request.

        Args:
            vault_uuid: The UUID of the Vault to fetch Item from
            item_uuid: The UUID of the Item to fetch File from
            file_uuid: The UUID of the File to fetch
            inline_files: Tells server to return the base64-encoded file contents in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_1_password_connect_activity_api(
                "/vaults/{vaultUuid}/items/{itemUuid}/files/{fileUuid}"
            ),
            path_params=[
                param[UUID]("vaultUuid", vault_uuid),
                param[UUID]("itemUuid", item_uuid),
                param[UUID]("fileUuid", file_uuid),
            ],
            query_params=[param[bool | None]("inline_files", inline_files)],
            auth_scheme=self._auth.connect_token,
            decoder=async_json_decoder[File],
            error_mapper=get_details_of_file_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_item_files(
        self,
        vault_uuid: UUID,
        item_uuid: UUID,
        *,
        inline_files: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[File], GetItemFilesErrorBody]:
        """Send a ``GET`` request.

        Args:
            vault_uuid: The UUID of the Vault to fetch Items from
            item_uuid: The UUID of the Item to fetch files from
            inline_files: Tells server to return the base64-encoded file contents in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_1_password_connect_activity_api(
                "/vaults/{vaultUuid}/items/{itemUuid}/files"
            ),
            path_params=[param[UUID]("vaultUuid", vault_uuid), param[UUID]("itemUuid", item_uuid)],
            query_params=[param[bool | None]("inline_files", inline_files)],
            auth_scheme=self._auth.connect_token,
            decoder=async_json_decoder[list[File]],
            error_mapper=get_item_files_error_mapper,
            request_options=request_options,
        )

    async def get_file_by_id(
        self,
        vault_uuid: UUID,
        item_uuid: UUID,
        file_uuid: UUID,
        *,
        inline_files: bool | None = False,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[File, GetFileByIdErrorBody]:
        """Returns the metadata for a specific file attached to an item within the specified vault.

        Args:
            vault_uuid: The UUID of the vault.
            item_uuid: The UUID of the item.
            file_uuid: The UUID of the file.
            inline_files: When set to true, file content is included inline in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_1_password_connect_activity_api(
                "/v1/vaults/{vaultUuid}/items/{itemUuid}/files/{fileUuid}"
            ),
            path_params=[
                param[UUID]("vaultUuid", vault_uuid),
                param[UUID]("itemUuid", item_uuid),
                param[UUID]("fileUuid", file_uuid),
            ],
            query_params=[param[bool | None]("inline_files", inline_files)],
            decoder=async_json_decoder[File],
            error_mapper=get_file_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_file_content(
        self,
        vault_uuid: UUID,
        item_uuid: UUID,
        file_uuid: UUID,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AsyncFileResponse, GetFileContentErrorBody]:
        """Returns the raw content of a specific file attached to an item within the specified vault. The response is
        the binary file content.

        Args:
            vault_uuid: The UUID of the vault.
            item_uuid: The UUID of the item.
            file_uuid: The UUID of the file.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the body unread or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_1_password_connect_activity_api(
                "/v1/vaults/{vaultUuid}/items/{itemUuid}/files/{fileUuid}/content"
            ),
            path_params=[
                param[UUID]("vaultUuid", vault_uuid),
                param[UUID]("itemUuid", item_uuid),
                param[UUID]("fileUuid", file_uuid),
            ],
            decoder=async_file_decoder,
            error_mapper=get_file_content_error_mapper,
            request_options=request_options,
        )

    async def list_files(
        self,
        vault_uuid: UUID,
        item_uuid: UUID,
        *,
        inline_files: bool | None = False,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[File], ListFilesErrorBody]:
        """Returns a list of all files attached to the specified item within the given vault. Each file entry includes
        its unique identifier, name, size, and content path.

        Args:
            vault_uuid: The UUID of the vault.
            item_uuid: The UUID of the item.
            inline_files: When set to true, file content is included inline in the response.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_1_password_connect_activity_api(
                "/v1/vaults/{vaultUuid}/items/{itemUuid}/files"
            ),
            path_params=[param[UUID]("vaultUuid", vault_uuid), param[UUID]("itemUuid", item_uuid)],
            query_params=[param[bool | None]("inline_files", inline_files)],
            decoder=async_json_decoder[list[File]],
            error_mapper=list_files_error_mapper,
            request_options=request_options,
        )
