from __future__ import annotations

from uuid import UUID

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_vault_by_id1_error import GetVaultById1ErrorBody, get_vault_by_id1_error_mapper
from ..errors.get_vault_by_id_error import GetVaultByIdErrorBody, get_vault_by_id_error_mapper
from ..errors.get_vaults_error import GetVaultsErrorBody, get_vaults_error_mapper
from ..errors.list_vaults_error import ListVaultsErrorBody, list_vaults_error_mapper
from ..models.vault1_password_connect_server_vaults_api import Vault1PasswordConnectServerVaultsApi
from ..server.server import Server


class Vaults:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VaultsWithRawResponse(client, server, auth)

    def get_vault_by_id1(
        self, vault_uuid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Vault1PasswordConnectServerVaultsApi:
        """Send a ``GET`` request.

        Args:
            vault_uuid: The UUID of the Vault to fetch Items from
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Invalid or missing token Unauthorized access Vault not found ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(self._with_raw_response.get_vault_by_id1(vault_uuid, request_options=request_options))

    def get_vaults(
        self, *, filter_: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> list[Vault1PasswordConnectServerVaultsApi]:
        """Send a ``GET`` request.

        Args:
            filter_: Filter the Vault collection based on Vault name using SCIM eq filter
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Invalid or missing token ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(self._with_raw_response.get_vaults(filter_=filter_, request_options=request_options))

    def get_vault_by_id(
        self, vault_uuid: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> Vault1PasswordConnectServerVaultsApi:
        """Returns detailed information about a specific vault identified by its UUID, including its name, description,
        attribute version, content version, and item count.

        Args:
            vault_uuid: The UUID of the vault.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully retrieved vault details

        Raises:
            ApiError: Authentication credentials are missing or invalid The requested resource was not found ``error``
                is ``Error1PasswordConnectActivityApi | RawError``."""
        return unwrap(self._with_raw_response.get_vault_by_id(vault_uuid, request_options=request_options))

    def list_vaults(
        self, *, filter_: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> list[Vault1PasswordConnectServerVaultsApi]:
        """Returns a list of all vaults the Connect server has been authorized to access. Each vault includes its unique
        identifier, name, description, and attribute version.

        Args:
            filter_: A SCIM-style filter to narrow results. For example, use title eq "Example" to filter items by
                title.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully retrieved vaults

        Raises:
            ApiError: Authentication credentials are missing or invalid ``error`` is ``Error1PasswordConnectActivityApi
                | RawError``."""
        return unwrap(self._with_raw_response.list_vaults(filter_=filter_, request_options=request_options))

    @property
    def with_raw_response(self) -> VaultsWithRawResponse:
        return self._with_raw_response


class AsyncVaults:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVaultsWithRawResponse(client, server, auth)

    async def get_vault_by_id1(
        self, vault_uuid: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Vault1PasswordConnectServerVaultsApi:
        """Send a ``GET`` request.

        Args:
            vault_uuid: The UUID of the Vault to fetch Items from
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Invalid or missing token Unauthorized access Vault not found ``error`` is ``ErrorResponse |
                RawError``."""
        return unwrap(await self._with_raw_response.get_vault_by_id1(vault_uuid, request_options=request_options))

    async def get_vaults(
        self, *, filter_: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[Vault1PasswordConnectServerVaultsApi]:
        """Send a ``GET`` request.

        Args:
            filter_: Filter the Vault collection based on Vault name using SCIM eq filter
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Invalid or missing token ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(await self._with_raw_response.get_vaults(filter_=filter_, request_options=request_options))

    async def get_vault_by_id(
        self, vault_uuid: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Vault1PasswordConnectServerVaultsApi:
        """Returns detailed information about a specific vault identified by its UUID, including its name, description,
        attribute version, content version, and item count.

        Args:
            vault_uuid: The UUID of the vault.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully retrieved vault details

        Raises:
            ApiError: Authentication credentials are missing or invalid The requested resource was not found ``error``
                is ``Error1PasswordConnectActivityApi | RawError``."""
        return unwrap(await self._with_raw_response.get_vault_by_id(vault_uuid, request_options=request_options))

    async def list_vaults(
        self, *, filter_: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[Vault1PasswordConnectServerVaultsApi]:
        """Returns a list of all vaults the Connect server has been authorized to access. Each vault includes its unique
        identifier, name, description, and attribute version.

        Args:
            filter_: A SCIM-style filter to narrow results. For example, use title eq "Example" to filter items by
                title.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully retrieved vaults

        Raises:
            ApiError: Authentication credentials are missing or invalid ``error`` is ``Error1PasswordConnectActivityApi
                | RawError``."""
        return unwrap(await self._with_raw_response.list_vaults(filter_=filter_, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncVaultsWithRawResponse:
        return self._with_raw_response


class VaultsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_vault_by_id1(
        self, vault_uuid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Vault1PasswordConnectServerVaultsApi, GetVaultById1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            vault_uuid: The UUID of the Vault to fetch Items from
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary_1_password_connect_health_api("/vaults/{vaultUuid}"),
            path_params=[param[str]("vaultUuid", vault_uuid)],
            auth_scheme=self._auth.connect_token,
            decoder=json_decoder[Vault1PasswordConnectServerVaultsApi],
            error_mapper=get_vault_by_id1_error_mapper,
            request_options=request_options,
        )

    def get_vaults(
        self, *, filter_: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[Vault1PasswordConnectServerVaultsApi], GetVaultsErrorBody]:
        """Send a ``GET`` request.

        Args:
            filter_: Filter the Vault collection based on Vault name using SCIM eq filter
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary_1_password_connect_health_api("/vaults"),
            query_params=[param[str | None]("filter", filter_)],
            auth_scheme=self._auth.connect_token,
            decoder=json_decoder[list[Vault1PasswordConnectServerVaultsApi]],
            error_mapper=get_vaults_error_mapper,
            request_options=request_options,
        )

    def get_vault_by_id(
        self, vault_uuid: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Vault1PasswordConnectServerVaultsApi, GetVaultByIdErrorBody]:
        """Returns detailed information about a specific vault identified by its UUID, including its name, description,
        attribute version, content version, and item count.

        Args:
            vault_uuid: The UUID of the vault.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary_1_password_connect_health_api("/v1/vaults/{vaultUuid}"),
            path_params=[param[UUID]("vaultUuid", vault_uuid)],
            auth_scheme=self._auth.connect_token,
            decoder=json_decoder[Vault1PasswordConnectServerVaultsApi],
            error_mapper=get_vault_by_id_error_mapper,
            request_options=request_options,
        )

    def list_vaults(
        self, *, filter_: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[Vault1PasswordConnectServerVaultsApi], ListVaultsErrorBody]:
        """Returns a list of all vaults the Connect server has been authorized to access. Each vault includes its unique
        identifier, name, description, and attribute version.

        Args:
            filter_: A SCIM-style filter to narrow results. For example, use title eq "Example" to filter items by
                title.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary_1_password_connect_health_api("/v1/vaults"),
            query_params=[param[str | None]("filter", filter_)],
            auth_scheme=self._auth.connect_token,
            decoder=json_decoder[list[Vault1PasswordConnectServerVaultsApi]],
            error_mapper=list_vaults_error_mapper,
            request_options=request_options,
        )


class AsyncVaultsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_vault_by_id1(
        self, vault_uuid: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Vault1PasswordConnectServerVaultsApi, GetVaultById1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            vault_uuid: The UUID of the Vault to fetch Items from
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary_1_password_connect_health_api("/vaults/{vaultUuid}"),
            path_params=[param[str]("vaultUuid", vault_uuid)],
            auth_scheme=self._auth.connect_token,
            decoder=async_json_decoder[Vault1PasswordConnectServerVaultsApi],
            error_mapper=get_vault_by_id1_error_mapper,
            request_options=request_options,
        )

    async def get_vaults(
        self, *, filter_: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[Vault1PasswordConnectServerVaultsApi], GetVaultsErrorBody]:
        """Send a ``GET`` request.

        Args:
            filter_: Filter the Vault collection based on Vault name using SCIM eq filter
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary_1_password_connect_health_api("/vaults"),
            query_params=[param[str | None]("filter", filter_)],
            auth_scheme=self._auth.connect_token,
            decoder=async_json_decoder[list[Vault1PasswordConnectServerVaultsApi]],
            error_mapper=get_vaults_error_mapper,
            request_options=request_options,
        )

    async def get_vault_by_id(
        self, vault_uuid: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Vault1PasswordConnectServerVaultsApi, GetVaultByIdErrorBody]:
        """Returns detailed information about a specific vault identified by its UUID, including its name, description,
        attribute version, content version, and item count.

        Args:
            vault_uuid: The UUID of the vault.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary_1_password_connect_health_api("/v1/vaults/{vaultUuid}"),
            path_params=[param[UUID]("vaultUuid", vault_uuid)],
            auth_scheme=self._auth.connect_token,
            decoder=async_json_decoder[Vault1PasswordConnectServerVaultsApi],
            error_mapper=get_vault_by_id_error_mapper,
            request_options=request_options,
        )

    async def list_vaults(
        self, *, filter_: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[Vault1PasswordConnectServerVaultsApi], ListVaultsErrorBody]:
        """Returns a list of all vaults the Connect server has been authorized to access. Each vault includes its unique
        identifier, name, description, and attribute version.

        Args:
            filter_: A SCIM-style filter to narrow results. For example, use title eq "Example" to filter items by
                title.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary_1_password_connect_health_api("/v1/vaults"),
            query_params=[param[str | None]("filter", filter_)],
            auth_scheme=self._auth.connect_token,
            decoder=async_json_decoder[list[Vault1PasswordConnectServerVaultsApi]],
            error_mapper=list_vaults_error_mapper,
            request_options=request_options,
        )
