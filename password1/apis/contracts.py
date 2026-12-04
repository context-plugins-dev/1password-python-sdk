from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    AnySchemes,
    ApiResult,
    AsyncAnySchemes,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    RFC3339DateTime,
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    empty_response,
    for_scopes,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_api_contracts_v1_by_id_error import (
    DeleteApiContractsV1ByIdErrorBody,
    delete_api_contracts_v1_by_id_error_mapper,
)
from ..errors.get_api_contracts_v1_by_id_error import (
    GetApiContractsV1ByIdErrorBody,
    get_api_contracts_v1_by_id_error_mapper,
)
from ..errors.get_api_contracts_v1_error import GetApiContractsV1ErrorBody, get_api_contracts_v1_error_mapper
from ..errors.put_api_contracts_v1_error import PutApiContractsV1ErrorBody, put_api_contracts_v1_error_mapper
from ..models.contract import Contract, ContractDict
from ..models.contract_page import ContractPage
from ..server.server import Server


class Contracts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ContractsWithRawResponse(client, server, auth)

    def delete_api_contracts_v1_by_id(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Deletes a contract by its SaaS Manager ID or by your own external ID.

        **Required scope:** ``Contracts.Write`` (Write access to contracts)

        Args:
            id_: The contract's SaaS Manager ID, or the external ID you assigned when importing it.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(self._with_raw_response.delete_api_contracts_v1_by_id(id_, request_options=request_options))

    def get_api_contracts_v1(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ContractPage:
        """Returns a paginated list of the contracts in your organization. Use ``filter`` and ``q`` to narrow the
        results, and follow the ``next`` link (also provided in the ``link`` response header) to page through large
        result sets.

        **Required scope:** ``Contracts.Read`` (Read-only access to contracts)

        Args:
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``createdBy.email``, ``createdBy.name``, ``createdBy.userId``,
                ``documents[description]``, ``documents[id]``, ``documents[linkUrl]``, ``externalId``, ``id``,
                ``lastModifiedBy.email``, ``lastModifiedBy.name``, ``lastModifiedBy.userId``, ``lineItems[currency]``,
                ``lineItems[description]``, ``lineItems[externalId]``, ``lineItems[id]``, ``lineItems[notes]``,
                ``notes``, ``paymentMethod``, ``type``, ``vendorName`` - **number:** ``lineItems[amount]``,
                ``lineItems[unitCount]``, ``terminationNoticeDays`` - **date:** ``agreementDate``, ``createdDtm``,
                ``lastModifiedDtm``, ``lineItems[endDate]``, ``lineItems[startDate]``, ``renewalDate``, ``startDate`` -
                **boolean:** ``deleted``, ``isAutomaticRenewal`` **Filter examples** - ``vendorName eq "Agilebits Inc"``
                — Contracts whose vendor is "Agilebits Inc" - ``vendorName sw "Micros"`` — Contracts with vendors
                starting with "Micros", e.g. "Microsoft" - ``lineItems[unitCount gt 100]`` — Contracts with a line item
                of more than 100 units - ``isAutomaticRenewal eq true`` — Contracts that automatically renew -
                ``agreementDate ge "2021-06-01"`` — Contracts with agreement dates on or after 1 Jun 2021
            q: Free-text search across the resource's displayable fields.
            since: Only return items modified at or after this ISO-8601 timestamp.
            until: Only return items modified at or before this ISO-8601 timestamp.
            after: Opaque pagination cursor supplied by SaaS Manager via the ``link`` response header and the ``next``
                field.
            limit: Maximum number of items to return per page (default 100, maximum 1000).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(
            self._with_raw_response.get_api_contracts_v1(
                filter_=filter_,
                q=q,
                since=since,
                until=until,
                after=after,
                limit=limit,
                request_options=request_options,
            ),
        )

    def get_api_contracts_v1_by_id(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Contract:
        """Fetches a single contract by its SaaS Manager ID or by your own external ID.

        **Required scope:** ``Contracts.Read`` (Read-only access to contracts)

        Args:
            id_: The contract's SaaS Manager ID, or the external ID you assigned when importing it.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(self._with_raw_response.get_api_contracts_v1_by_id(id_, request_options=request_options))

    def put_api_contracts_v1(
        self, body: Contract | ContractDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> Contract:
        """Creates a contract, or updates an existing one matched by its ``id`` or your own ``externalId``. Either all
        line items carry an ``externalId`` or none do. Set the business owner with ``businessOwnerEmail``.

        **Required scope:** ``Contracts.Write`` (Write access to contracts)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(self._with_raw_response.put_api_contracts_v1(body, request_options=request_options))

    @property
    def with_raw_response(self) -> ContractsWithRawResponse:
        return self._with_raw_response


class AsyncContracts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncContractsWithRawResponse(client, server, auth)

    async def delete_api_contracts_v1_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a contract by its SaaS Manager ID or by your own external ID.

        **Required scope:** ``Contracts.Write`` (Write access to contracts)

        Args:
            id_: The contract's SaaS Manager ID, or the external ID you assigned when importing it.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(await self._with_raw_response.delete_api_contracts_v1_by_id(id_, request_options=request_options))

    async def get_api_contracts_v1(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ContractPage:
        """Returns a paginated list of the contracts in your organization. Use ``filter`` and ``q`` to narrow the
        results, and follow the ``next`` link (also provided in the ``link`` response header) to page through large
        result sets.

        **Required scope:** ``Contracts.Read`` (Read-only access to contracts)

        Args:
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``createdBy.email``, ``createdBy.name``, ``createdBy.userId``,
                ``documents[description]``, ``documents[id]``, ``documents[linkUrl]``, ``externalId``, ``id``,
                ``lastModifiedBy.email``, ``lastModifiedBy.name``, ``lastModifiedBy.userId``, ``lineItems[currency]``,
                ``lineItems[description]``, ``lineItems[externalId]``, ``lineItems[id]``, ``lineItems[notes]``,
                ``notes``, ``paymentMethod``, ``type``, ``vendorName`` - **number:** ``lineItems[amount]``,
                ``lineItems[unitCount]``, ``terminationNoticeDays`` - **date:** ``agreementDate``, ``createdDtm``,
                ``lastModifiedDtm``, ``lineItems[endDate]``, ``lineItems[startDate]``, ``renewalDate``, ``startDate`` -
                **boolean:** ``deleted``, ``isAutomaticRenewal`` **Filter examples** - ``vendorName eq "Agilebits Inc"``
                — Contracts whose vendor is "Agilebits Inc" - ``vendorName sw "Micros"`` — Contracts with vendors
                starting with "Micros", e.g. "Microsoft" - ``lineItems[unitCount gt 100]`` — Contracts with a line item
                of more than 100 units - ``isAutomaticRenewal eq true`` — Contracts that automatically renew -
                ``agreementDate ge "2021-06-01"`` — Contracts with agreement dates on or after 1 Jun 2021
            q: Free-text search across the resource's displayable fields.
            since: Only return items modified at or after this ISO-8601 timestamp.
            until: Only return items modified at or before this ISO-8601 timestamp.
            after: Opaque pagination cursor supplied by SaaS Manager via the ``link`` response header and the ``next``
                field.
            limit: Maximum number of items to return per page (default 100, maximum 1000).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(
            await self._with_raw_response.get_api_contracts_v1(
                filter_=filter_,
                q=q,
                since=since,
                until=until,
                after=after,
                limit=limit,
                request_options=request_options,
            ),
        )

    async def get_api_contracts_v1_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Contract:
        """Fetches a single contract by its SaaS Manager ID or by your own external ID.

        **Required scope:** ``Contracts.Read`` (Read-only access to contracts)

        Args:
            id_: The contract's SaaS Manager ID, or the external ID you assigned when importing it.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(await self._with_raw_response.get_api_contracts_v1_by_id(id_, request_options=request_options))

    async def put_api_contracts_v1(
        self, body: Contract | ContractDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Contract:
        """Creates a contract, or updates an existing one matched by its ``id`` or your own ``externalId``. Either all
        line items carry an ``externalId`` or none do. Set the business owner with ``businessOwnerEmail``.

        **Required scope:** ``Contracts.Write`` (Write access to contracts)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(await self._with_raw_response.put_api_contracts_v1(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncContractsWithRawResponse:
        return self._with_raw_response


class ContractsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_api_contracts_v1_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteApiContractsV1ByIdErrorBody]:
        """Deletes a contract by its SaaS Manager ID or by your own external ID.

        **Required scope:** ``Contracts.Write`` (Write access to contracts)

        Args:
            id_: The contract's SaaS Manager ID, or the external ID you assigned when importing it.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_saa_s_manager_applications_api("/api/contracts/v1/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code,
                for_scopes(self._auth.oauth2_client_credentials, "Contracts.Write"),
            ),
            decoder=empty_response,
            error_mapper=delete_api_contracts_v1_by_id_error_mapper,
            request_options=request_options,
        )

    def get_api_contracts_v1(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ContractPage, GetApiContractsV1ErrorBody]:
        """Returns a paginated list of the contracts in your organization. Use ``filter`` and ``q`` to narrow the
        results, and follow the ``next`` link (also provided in the ``link`` response header) to page through large
        result sets.

        **Required scope:** ``Contracts.Read`` (Read-only access to contracts)

        Args:
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``createdBy.email``, ``createdBy.name``, ``createdBy.userId``,
                ``documents[description]``, ``documents[id]``, ``documents[linkUrl]``, ``externalId``, ``id``,
                ``lastModifiedBy.email``, ``lastModifiedBy.name``, ``lastModifiedBy.userId``, ``lineItems[currency]``,
                ``lineItems[description]``, ``lineItems[externalId]``, ``lineItems[id]``, ``lineItems[notes]``,
                ``notes``, ``paymentMethod``, ``type``, ``vendorName`` - **number:** ``lineItems[amount]``,
                ``lineItems[unitCount]``, ``terminationNoticeDays`` - **date:** ``agreementDate``, ``createdDtm``,
                ``lastModifiedDtm``, ``lineItems[endDate]``, ``lineItems[startDate]``, ``renewalDate``, ``startDate`` -
                **boolean:** ``deleted``, ``isAutomaticRenewal`` **Filter examples** - ``vendorName eq "Agilebits Inc"``
                — Contracts whose vendor is "Agilebits Inc" - ``vendorName sw "Micros"`` — Contracts with vendors
                starting with "Micros", e.g. "Microsoft" - ``lineItems[unitCount gt 100]`` — Contracts with a line item
                of more than 100 units - ``isAutomaticRenewal eq true`` — Contracts that automatically renew -
                ``agreementDate ge "2021-06-01"`` — Contracts with agreement dates on or after 1 Jun 2021
            q: Free-text search across the resource's displayable fields.
            since: Only return items modified at or after this ISO-8601 timestamp.
            until: Only return items modified at or before this ISO-8601 timestamp.
            after: Opaque pagination cursor supplied by SaaS Manager via the ``link`` response header and the ``next``
                field.
            limit: Maximum number of items to return per page (default 100, maximum 1000).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/contracts/v1"),
            query_params=[
                param[str | None]("filter", filter_),
                param[str | None]("q", q),
                param[RFC3339DateTime | None]("since", since),
                param[RFC3339DateTime | None]("until", until),
                param[str | None]("after", after),
                param[int | None]("limit", limit),
            ],
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Contracts.Read")
            ),
            decoder=json_decoder[ContractPage],
            error_mapper=get_api_contracts_v1_error_mapper,
            request_options=request_options,
        )

    def get_api_contracts_v1_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Contract, GetApiContractsV1ByIdErrorBody]:
        """Fetches a single contract by its SaaS Manager ID or by your own external ID.

        **Required scope:** ``Contracts.Read`` (Read-only access to contracts)

        Args:
            id_: The contract's SaaS Manager ID, or the external ID you assigned when importing it.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/contracts/v1/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Contracts.Read")
            ),
            decoder=json_decoder[Contract],
            error_mapper=get_api_contracts_v1_by_id_error_mapper,
            request_options=request_options,
        )

    def put_api_contracts_v1(
        self, body: Contract | ContractDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Contract, PutApiContractsV1ErrorBody]:
        """Creates a contract, or updates an existing one matched by its ``id`` or your own ``externalId``. Either all
        line items carry an ``externalId`` or none do. Set the business owner with ``businessOwnerEmail``.

        **Required scope:** ``Contracts.Write`` (Write access to contracts)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_saa_s_manager_applications_api("/api/contracts/v1"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Contract | ContractDict](body),
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code,
                for_scopes(self._auth.oauth2_client_credentials, "Contracts.Write"),
            ),
            decoder=json_decoder[Contract],
            error_mapper=put_api_contracts_v1_error_mapper,
            request_options=request_options,
        )


class AsyncContractsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_api_contracts_v1_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteApiContractsV1ByIdErrorBody]:
        """Deletes a contract by its SaaS Manager ID or by your own external ID.

        **Required scope:** ``Contracts.Write`` (Write access to contracts)

        Args:
            id_: The contract's SaaS Manager ID, or the external ID you assigned when importing it.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_saa_s_manager_applications_api("/api/contracts/v1/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code,
                for_scopes(self._auth.oauth2_client_credentials, "Contracts.Write"),
            ),
            decoder=async_empty_response,
            error_mapper=delete_api_contracts_v1_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_api_contracts_v1(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ContractPage, GetApiContractsV1ErrorBody]:
        """Returns a paginated list of the contracts in your organization. Use ``filter`` and ``q`` to narrow the
        results, and follow the ``next`` link (also provided in the ``link`` response header) to page through large
        result sets.

        **Required scope:** ``Contracts.Read`` (Read-only access to contracts)

        Args:
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``createdBy.email``, ``createdBy.name``, ``createdBy.userId``,
                ``documents[description]``, ``documents[id]``, ``documents[linkUrl]``, ``externalId``, ``id``,
                ``lastModifiedBy.email``, ``lastModifiedBy.name``, ``lastModifiedBy.userId``, ``lineItems[currency]``,
                ``lineItems[description]``, ``lineItems[externalId]``, ``lineItems[id]``, ``lineItems[notes]``,
                ``notes``, ``paymentMethod``, ``type``, ``vendorName`` - **number:** ``lineItems[amount]``,
                ``lineItems[unitCount]``, ``terminationNoticeDays`` - **date:** ``agreementDate``, ``createdDtm``,
                ``lastModifiedDtm``, ``lineItems[endDate]``, ``lineItems[startDate]``, ``renewalDate``, ``startDate`` -
                **boolean:** ``deleted``, ``isAutomaticRenewal`` **Filter examples** - ``vendorName eq "Agilebits Inc"``
                — Contracts whose vendor is "Agilebits Inc" - ``vendorName sw "Micros"`` — Contracts with vendors
                starting with "Micros", e.g. "Microsoft" - ``lineItems[unitCount gt 100]`` — Contracts with a line item
                of more than 100 units - ``isAutomaticRenewal eq true`` — Contracts that automatically renew -
                ``agreementDate ge "2021-06-01"`` — Contracts with agreement dates on or after 1 Jun 2021
            q: Free-text search across the resource's displayable fields.
            since: Only return items modified at or after this ISO-8601 timestamp.
            until: Only return items modified at or before this ISO-8601 timestamp.
            after: Opaque pagination cursor supplied by SaaS Manager via the ``link`` response header and the ``next``
                field.
            limit: Maximum number of items to return per page (default 100, maximum 1000).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/contracts/v1"),
            query_params=[
                param[str | None]("filter", filter_),
                param[str | None]("q", q),
                param[RFC3339DateTime | None]("since", since),
                param[RFC3339DateTime | None]("until", until),
                param[str | None]("after", after),
                param[int | None]("limit", limit),
            ],
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Contracts.Read")
            ),
            decoder=async_json_decoder[ContractPage],
            error_mapper=get_api_contracts_v1_error_mapper,
            request_options=request_options,
        )

    async def get_api_contracts_v1_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Contract, GetApiContractsV1ByIdErrorBody]:
        """Fetches a single contract by its SaaS Manager ID or by your own external ID.

        **Required scope:** ``Contracts.Read`` (Read-only access to contracts)

        Args:
            id_: The contract's SaaS Manager ID, or the external ID you assigned when importing it.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/contracts/v1/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Contracts.Read")
            ),
            decoder=async_json_decoder[Contract],
            error_mapper=get_api_contracts_v1_by_id_error_mapper,
            request_options=request_options,
        )

    async def put_api_contracts_v1(
        self, body: Contract | ContractDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Contract, PutApiContractsV1ErrorBody]:
        """Creates a contract, or updates an existing one matched by its ``id`` or your own ``externalId``. Either all
        line items carry an ``externalId`` or none do. Set the business owner with ``businessOwnerEmail``.

        **Required scope:** ``Contracts.Write`` (Write access to contracts)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_saa_s_manager_applications_api("/api/contracts/v1"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Contract | ContractDict](body),
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code,
                for_scopes(self._auth.oauth2_client_credentials, "Contracts.Write"),
            ),
            decoder=async_json_decoder[Contract],
            error_mapper=put_api_contracts_v1_error_mapper,
            request_options=request_options,
        )
