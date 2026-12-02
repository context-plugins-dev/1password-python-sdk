from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_item_error import CreateItemErrorBody, create_item_error_mapper
from ..errors.delete_item_error import DeleteItemErrorBody, delete_item_error_mapper
from ..errors.get_item_by_id_error import GetItemByIdErrorBody, get_item_by_id_error_mapper
from ..errors.list_items_error import ListItemsErrorBody, list_items_error_mapper
from ..errors.patch_item_error import PatchItemErrorBody, patch_item_error_mapper
from ..errors.replace_item_error import ReplaceItemErrorBody, replace_item_error_mapper
from ..models.full_item import FullItem, FullItemDict
from ..models.item1_password_connect_server_items_api import Item1PasswordConnectServerItemsApi
from ..models.json_patch import JsonPatch, JsonPatchDict
from ..server.server import Server


class Items:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ItemsWithRawResponse(client, server, auth)

    def create_item(
        self, vault_uuid: UUID, body: FullItem | FullItemDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> FullItem:
        """Creates a new item in the specified vault. The request body must include a FullItem object containing the
        information needed to create the item, including the vault reference, category, title, and fields.

        Args:
            vault_uuid: The UUID of the vault.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully created item

        Raises:
            ApiError: Bad request due to invalid input Authentication credentials are missing or invalid The requested
                resource was not found ``error`` is ``Error1PasswordConnectServerActivityApi | RawError``."""
        return unwrap(self._with_raw_response.create_item(vault_uuid, body, request_options=request_options))

    def delete_item(
        self, vault_uuid: UUID, item_uuid: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Permanently deletes an item identified by its UUID from the specified vault. This action cannot be undone.

        Args:
            vault_uuid: The UUID of the vault.
            item_uuid: The UUID of the item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted item

        Raises:
            ApiError: Authentication credentials are missing or invalid The requested resource was not found ``error``
                is ``Error1PasswordConnectServerActivityApi | RawError``."""
        return unwrap(self._with_raw_response.delete_item(vault_uuid, item_uuid, request_options=request_options))

    def get_item_by_id(
        self, vault_uuid: UUID, item_uuid: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> FullItem:
        """Returns the full details of an item identified by its UUID within the specified vault. This includes all
        fields, sections, URLs, and associated metadata.

        Args:
            vault_uuid: The UUID of the vault.
            item_uuid: The UUID of the item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully retrieved item details

        Raises:
            ApiError: Authentication credentials are missing or invalid The requested resource was not found ``error``
                is ``Error1PasswordConnectServerActivityApi | RawError``."""
        return unwrap(self._with_raw_response.get_item_by_id(vault_uuid, item_uuid, request_options=request_options))

    def list_items(
        self, vault_uuid: UUID, *, filter_: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> list[Item1PasswordConnectServerItemsApi]:
        """Returns a list of items stored in the specified vault. Results can be filtered by title using the filter
        query parameter. Each returned item includes basic metadata but not the full item details or field values.

        Args:
            vault_uuid: The UUID of the vault.
            filter_: A SCIM-style filter to narrow results. For example, use title eq "Example" to filter items by
                title.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully retrieved items

        Raises:
            ApiError: Authentication credentials are missing or invalid The requested resource was not found ``error``
                is ``Error1PasswordConnectServerActivityApi | RawError``."""
        return unwrap(self._with_raw_response.list_items(vault_uuid, filter_=filter_, request_options=request_options))

    def patch_item(
        self,
        vault_uuid: UUID,
        item_uuid: UUID,
        body: list[JsonPatch | JsonPatchDict],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FullItem:
        """Applies an add, remove, or replace operation on an item or the fields of an item using the RFC6902 JSON Patch
        document standard. This allows partial updates to items without replacing the entire object.

        Args:
            vault_uuid: The UUID of the vault.
            item_uuid: The UUID of the item.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully updated item

        Raises:
            ApiError: Bad request due to invalid input Authentication credentials are missing or invalid The requested
                resource was not found ``error`` is ``Error1PasswordConnectServerActivityApi | RawError``."""
        return unwrap(self._with_raw_response.patch_item(vault_uuid, item_uuid, body, request_options=request_options))

    def replace_item(
        self,
        vault_uuid: UUID,
        item_uuid: UUID,
        body: FullItem | FullItemDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> FullItem:
        """Replaces an entire item with new fields and values in the specified vault. The request body must include a
        complete FullItem object that will replace the existing item.

        Args:
            vault_uuid: The UUID of the vault.
            item_uuid: The UUID of the item.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully replaced item

        Raises:
            ApiError: Bad request due to invalid input Authentication credentials are missing or invalid The requested
                resource was not found ``error`` is ``Error1PasswordConnectServerActivityApi | RawError``."""
        return unwrap(
            self._with_raw_response.replace_item(vault_uuid, item_uuid, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ItemsWithRawResponse:
        return self._with_raw_response


class AsyncItems:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncItemsWithRawResponse(client, server, auth)

    async def create_item(
        self,
        vault_uuid: UUID,
        body: FullItem | FullItemDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FullItem:
        """Creates a new item in the specified vault. The request body must include a FullItem object containing the
        information needed to create the item, including the vault reference, category, title, and fields.

        Args:
            vault_uuid: The UUID of the vault.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully created item

        Raises:
            ApiError: Bad request due to invalid input Authentication credentials are missing or invalid The requested
                resource was not found ``error`` is ``Error1PasswordConnectServerActivityApi | RawError``."""
        return unwrap(await self._with_raw_response.create_item(vault_uuid, body, request_options=request_options))

    async def delete_item(
        self, vault_uuid: UUID, item_uuid: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Permanently deletes an item identified by its UUID from the specified vault. This action cannot be undone.

        Args:
            vault_uuid: The UUID of the vault.
            item_uuid: The UUID of the item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted item

        Raises:
            ApiError: Authentication credentials are missing or invalid The requested resource was not found ``error``
                is ``Error1PasswordConnectServerActivityApi | RawError``."""
        return unwrap(await self._with_raw_response.delete_item(vault_uuid, item_uuid, request_options=request_options))

    async def get_item_by_id(
        self, vault_uuid: UUID, item_uuid: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> FullItem:
        """Returns the full details of an item identified by its UUID within the specified vault. This includes all
        fields, sections, URLs, and associated metadata.

        Args:
            vault_uuid: The UUID of the vault.
            item_uuid: The UUID of the item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully retrieved item details

        Raises:
            ApiError: Authentication credentials are missing or invalid The requested resource was not found ``error``
                is ``Error1PasswordConnectServerActivityApi | RawError``."""
        return unwrap(
            await self._with_raw_response.get_item_by_id(vault_uuid, item_uuid, request_options=request_options)
        )

    async def list_items(
        self, vault_uuid: UUID, *, filter_: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[Item1PasswordConnectServerItemsApi]:
        """Returns a list of items stored in the specified vault. Results can be filtered by title using the filter
        query parameter. Each returned item includes basic metadata but not the full item details or field values.

        Args:
            vault_uuid: The UUID of the vault.
            filter_: A SCIM-style filter to narrow results. For example, use title eq "Example" to filter items by
                title.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully retrieved items

        Raises:
            ApiError: Authentication credentials are missing or invalid The requested resource was not found ``error``
                is ``Error1PasswordConnectServerActivityApi | RawError``."""
        return unwrap(
            await self._with_raw_response.list_items(vault_uuid, filter_=filter_, request_options=request_options)
        )

    async def patch_item(
        self,
        vault_uuid: UUID,
        item_uuid: UUID,
        body: list[JsonPatch | JsonPatchDict],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FullItem:
        """Applies an add, remove, or replace operation on an item or the fields of an item using the RFC6902 JSON Patch
        document standard. This allows partial updates to items without replacing the entire object.

        Args:
            vault_uuid: The UUID of the vault.
            item_uuid: The UUID of the item.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully updated item

        Raises:
            ApiError: Bad request due to invalid input Authentication credentials are missing or invalid The requested
                resource was not found ``error`` is ``Error1PasswordConnectServerActivityApi | RawError``."""
        return unwrap(
            await self._with_raw_response.patch_item(vault_uuid, item_uuid, body, request_options=request_options)
        )

    async def replace_item(
        self,
        vault_uuid: UUID,
        item_uuid: UUID,
        body: FullItem | FullItemDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> FullItem:
        """Replaces an entire item with new fields and values in the specified vault. The request body must include a
        complete FullItem object that will replace the existing item.

        Args:
            vault_uuid: The UUID of the vault.
            item_uuid: The UUID of the item.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully replaced item

        Raises:
            ApiError: Bad request due to invalid input Authentication credentials are missing or invalid The requested
                resource was not found ``error`` is ``Error1PasswordConnectServerActivityApi | RawError``."""
        return unwrap(
            await self._with_raw_response.replace_item(vault_uuid, item_uuid, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncItemsWithRawResponse:
        return self._with_raw_response


class ItemsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_item(
        self, vault_uuid: UUID, body: FullItem | FullItemDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FullItem, CreateItemErrorBody]:
        """Creates a new item in the specified vault. The request body must include a FullItem object containing the
        information needed to create the item, including the vault reference, category, title, and fields.

        Args:
            vault_uuid: The UUID of the vault.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_1_password_connect_server_activity_api("/v1/vaults/{vaultUuid}/items"),
            path_params=[param[UUID]("vaultUuid", vault_uuid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FullItem | FullItemDict](body),
            auth_scheme=self._auth.bearer_auth_1_password_connect_server_activity_api,
            decoder=json_decoder[FullItem],
            error_mapper=create_item_error_mapper,
            request_options=request_options,
        )

    def delete_item(
        self, vault_uuid: UUID, item_uuid: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteItemErrorBody]:
        """Permanently deletes an item identified by its UUID from the specified vault. This action cannot be undone.

        Args:
            vault_uuid: The UUID of the vault.
            item_uuid: The UUID of the item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_1_password_connect_server_activity_api(
                "/v1/vaults/{vaultUuid}/items/{itemUuid}"
            ),
            path_params=[param[UUID]("vaultUuid", vault_uuid), param[UUID]("itemUuid", item_uuid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth_1_password_connect_server_activity_api,
            decoder=empty_response,
            error_mapper=delete_item_error_mapper,
            request_options=request_options,
        )

    def get_item_by_id(
        self, vault_uuid: UUID, item_uuid: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[FullItem, GetItemByIdErrorBody]:
        """Returns the full details of an item identified by its UUID within the specified vault. This includes all
        fields, sections, URLs, and associated metadata.

        Args:
            vault_uuid: The UUID of the vault.
            item_uuid: The UUID of the item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_1_password_connect_server_activity_api(
                "/v1/vaults/{vaultUuid}/items/{itemUuid}"
            ),
            path_params=[param[UUID]("vaultUuid", vault_uuid), param[UUID]("itemUuid", item_uuid)],
            auth_scheme=self._auth.bearer_auth_1_password_connect_server_activity_api,
            decoder=json_decoder[FullItem],
            error_mapper=get_item_by_id_error_mapper,
            request_options=request_options,
        )

    def list_items(
        self, vault_uuid: UUID, *, filter_: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[Item1PasswordConnectServerItemsApi], ListItemsErrorBody]:
        """Returns a list of items stored in the specified vault. Results can be filtered by title using the filter
        query parameter. Each returned item includes basic metadata but not the full item details or field values.

        Args:
            vault_uuid: The UUID of the vault.
            filter_: A SCIM-style filter to narrow results. For example, use title eq "Example" to filter items by
                title.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_1_password_connect_server_activity_api("/v1/vaults/{vaultUuid}/items"),
            path_params=[param[UUID]("vaultUuid", vault_uuid)],
            query_params=[param[str | None]("filter", filter_)],
            auth_scheme=self._auth.bearer_auth_1_password_connect_server_activity_api,
            decoder=json_decoder[list[Item1PasswordConnectServerItemsApi]],
            error_mapper=list_items_error_mapper,
            request_options=request_options,
        )

    def patch_item(
        self,
        vault_uuid: UUID,
        item_uuid: UUID,
        body: list[JsonPatch | JsonPatchDict],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FullItem, PatchItemErrorBody]:
        """Applies an add, remove, or replace operation on an item or the fields of an item using the RFC6902 JSON Patch
        document standard. This allows partial updates to items without replacing the entire object.

        Args:
            vault_uuid: The UUID of the vault.
            item_uuid: The UUID of the item.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_1_password_connect_server_activity_api(
                "/v1/vaults/{vaultUuid}/items/{itemUuid}"
            ),
            path_params=[param[UUID]("vaultUuid", vault_uuid), param[UUID]("itemUuid", item_uuid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[list[JsonPatch | JsonPatchDict]](body),
            auth_scheme=self._auth.bearer_auth_1_password_connect_server_activity_api,
            decoder=json_decoder[FullItem],
            error_mapper=patch_item_error_mapper,
            request_options=request_options,
        )

    def replace_item(
        self,
        vault_uuid: UUID,
        item_uuid: UUID,
        body: FullItem | FullItemDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[FullItem, ReplaceItemErrorBody]:
        """Replaces an entire item with new fields and values in the specified vault. The request body must include a
        complete FullItem object that will replace the existing item.

        Args:
            vault_uuid: The UUID of the vault.
            item_uuid: The UUID of the item.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_1_password_connect_server_activity_api(
                "/v1/vaults/{vaultUuid}/items/{itemUuid}"
            ),
            path_params=[param[UUID]("vaultUuid", vault_uuid), param[UUID]("itemUuid", item_uuid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FullItem | FullItemDict](body),
            auth_scheme=self._auth.bearer_auth_1_password_connect_server_activity_api,
            decoder=json_decoder[FullItem],
            error_mapper=replace_item_error_mapper,
            request_options=request_options,
        )


class AsyncItemsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_item(
        self,
        vault_uuid: UUID,
        body: FullItem | FullItemDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FullItem, CreateItemErrorBody]:
        """Creates a new item in the specified vault. The request body must include a FullItem object containing the
        information needed to create the item, including the vault reference, category, title, and fields.

        Args:
            vault_uuid: The UUID of the vault.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_1_password_connect_server_activity_api("/v1/vaults/{vaultUuid}/items"),
            path_params=[param[UUID]("vaultUuid", vault_uuid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FullItem | FullItemDict](body),
            auth_scheme=self._auth.bearer_auth_1_password_connect_server_activity_api,
            decoder=async_json_decoder[FullItem],
            error_mapper=create_item_error_mapper,
            request_options=request_options,
        )

    async def delete_item(
        self, vault_uuid: UUID, item_uuid: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteItemErrorBody]:
        """Permanently deletes an item identified by its UUID from the specified vault. This action cannot be undone.

        Args:
            vault_uuid: The UUID of the vault.
            item_uuid: The UUID of the item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_1_password_connect_server_activity_api(
                "/v1/vaults/{vaultUuid}/items/{itemUuid}"
            ),
            path_params=[param[UUID]("vaultUuid", vault_uuid), param[UUID]("itemUuid", item_uuid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth_1_password_connect_server_activity_api,
            decoder=async_empty_response,
            error_mapper=delete_item_error_mapper,
            request_options=request_options,
        )

    async def get_item_by_id(
        self, vault_uuid: UUID, item_uuid: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[FullItem, GetItemByIdErrorBody]:
        """Returns the full details of an item identified by its UUID within the specified vault. This includes all
        fields, sections, URLs, and associated metadata.

        Args:
            vault_uuid: The UUID of the vault.
            item_uuid: The UUID of the item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_1_password_connect_server_activity_api(
                "/v1/vaults/{vaultUuid}/items/{itemUuid}"
            ),
            path_params=[param[UUID]("vaultUuid", vault_uuid), param[UUID]("itemUuid", item_uuid)],
            auth_scheme=self._auth.bearer_auth_1_password_connect_server_activity_api,
            decoder=async_json_decoder[FullItem],
            error_mapper=get_item_by_id_error_mapper,
            request_options=request_options,
        )

    async def list_items(
        self, vault_uuid: UUID, *, filter_: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[Item1PasswordConnectServerItemsApi], ListItemsErrorBody]:
        """Returns a list of items stored in the specified vault. Results can be filtered by title using the filter
        query parameter. Each returned item includes basic metadata but not the full item details or field values.

        Args:
            vault_uuid: The UUID of the vault.
            filter_: A SCIM-style filter to narrow results. For example, use title eq "Example" to filter items by
                title.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_1_password_connect_server_activity_api("/v1/vaults/{vaultUuid}/items"),
            path_params=[param[UUID]("vaultUuid", vault_uuid)],
            query_params=[param[str | None]("filter", filter_)],
            auth_scheme=self._auth.bearer_auth_1_password_connect_server_activity_api,
            decoder=async_json_decoder[list[Item1PasswordConnectServerItemsApi]],
            error_mapper=list_items_error_mapper,
            request_options=request_options,
        )

    async def patch_item(
        self,
        vault_uuid: UUID,
        item_uuid: UUID,
        body: list[JsonPatch | JsonPatchDict],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FullItem, PatchItemErrorBody]:
        """Applies an add, remove, or replace operation on an item or the fields of an item using the RFC6902 JSON Patch
        document standard. This allows partial updates to items without replacing the entire object.

        Args:
            vault_uuid: The UUID of the vault.
            item_uuid: The UUID of the item.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_1_password_connect_server_activity_api(
                "/v1/vaults/{vaultUuid}/items/{itemUuid}"
            ),
            path_params=[param[UUID]("vaultUuid", vault_uuid), param[UUID]("itemUuid", item_uuid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[list[JsonPatch | JsonPatchDict]](body),
            auth_scheme=self._auth.bearer_auth_1_password_connect_server_activity_api,
            decoder=async_json_decoder[FullItem],
            error_mapper=patch_item_error_mapper,
            request_options=request_options,
        )

    async def replace_item(
        self,
        vault_uuid: UUID,
        item_uuid: UUID,
        body: FullItem | FullItemDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[FullItem, ReplaceItemErrorBody]:
        """Replaces an entire item with new fields and values in the specified vault. The request body must include a
        complete FullItem object that will replace the existing item.

        Args:
            vault_uuid: The UUID of the vault.
            item_uuid: The UUID of the item.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_1_password_connect_server_activity_api(
                "/v1/vaults/{vaultUuid}/items/{itemUuid}"
            ),
            path_params=[param[UUID]("vaultUuid", vault_uuid), param[UUID]("itemUuid", item_uuid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[FullItem | FullItemDict](body),
            auth_scheme=self._auth.bearer_auth_1_password_connect_server_activity_api,
            decoder=async_json_decoder[FullItem],
            error_mapper=replace_item_error_mapper,
            request_options=request_options,
        )
