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
from ..errors.create_partner_account_error import CreatePartnerAccountErrorBody, create_partner_account_error_mapper
from ..errors.delete_partner_account_error import DeletePartnerAccountErrorBody, delete_partner_account_error_mapper
from ..errors.get_partner_account_error import GetPartnerAccountErrorBody, get_partner_account_error_mapper
from ..errors.update_partner_account_error import UpdatePartnerAccountErrorBody, update_partner_account_error_mapper
from ..models.account import Account
from ..models.create_account_request import CreateAccountRequest, CreateAccountRequestDict
from ..models.update_account_request import UpdateAccountRequest, UpdateAccountRequestDict
from ..server.server import Server


class Accounts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AccountsWithRawResponse(client, server, auth)

    def create_partner_account(
        self,
        body: CreateAccountRequest | CreateAccountRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Account:
        """Creates a new third-party partner billing account for a customer through the partner billing service. Returns
        the activation token used to create a partner billing link for the customer to complete provisioning. Append the
        activation token to a 1Password partnership redemption link to create the customer's partner billing link.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully created partner billing account

        Raises:
            ApiError: Bad request due to invalid input Authentication credentials are missing or invalid A billing
                account already exists for the specified account UID. ``error`` is ``Error | RawError``."""
        return unwrap(self._with_raw_response.create_partner_account(body, request_options=request_options))

    def delete_partner_account(self, account_uid: str, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Deactivates and removes a customer's third-party billing account from the partner billing service. After
        deletion, GET requests will no longer return account information for the customer account UID.

        Args:
            account_uid: The unique identifier for the customer's billing account, supplied by the partner. Can be up to
                200 characters long with alphanumeric characters (A-Z, a-z, 0-9), hyphens, and periods.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted the partner billing account

        Raises:
            ApiError: Authentication credentials are missing or invalid The requested resource was not found ``error``
                is ``Error | RawError``."""
        return unwrap(self._with_raw_response.delete_partner_account(account_uid, request_options=request_options))

    def get_partner_account(self, account_uid: str, *, request_options: RequestOptionsOrDict | None = None) -> Account:
        """Returns details about a customer's partner billing account, including the account type, domain, status,
        activation token, and scheduled end date if applicable.

        Args:
            account_uid: The unique identifier for the customer's billing account, supplied by the partner. Can be up to
                200 characters long with alphanumeric characters (A-Z, a-z, 0-9), hyphens, and periods.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully retrieved account details

        Raises:
            ApiError: Authentication credentials are missing or invalid The requested resource was not found ``error``
                is ``Error | RawError``."""
        return unwrap(self._with_raw_response.get_partner_account(account_uid, request_options=request_options))

    def update_partner_account(
        self,
        account_uid: str,
        body: UpdateAccountRequest | UpdateAccountRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Account:
        """Updates the date and time a customer's billing account is scheduled to be removed from the partner billing
        service. Use this endpoint to extend or shorten the billing period for a customer.

        Args:
            account_uid: The unique identifier for the customer's billing account, supplied by the partner. Can be up to
                200 characters long with alphanumeric characters (A-Z, a-z, 0-9), hyphens, and periods.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully updated account

        Raises:
            ApiError: Bad request due to invalid input Authentication credentials are missing or invalid The requested
                resource was not found ``error`` is ``Error | RawError``."""
        return unwrap(
            self._with_raw_response.update_partner_account(account_uid, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AccountsWithRawResponse:
        return self._with_raw_response


class AsyncAccounts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAccountsWithRawResponse(client, server, auth)

    async def create_partner_account(
        self,
        body: CreateAccountRequest | CreateAccountRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Account:
        """Creates a new third-party partner billing account for a customer through the partner billing service. Returns
        the activation token used to create a partner billing link for the customer to complete provisioning. Append the
        activation token to a 1Password partnership redemption link to create the customer's partner billing link.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully created partner billing account

        Raises:
            ApiError: Bad request due to invalid input Authentication credentials are missing or invalid A billing
                account already exists for the specified account UID. ``error`` is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.create_partner_account(body, request_options=request_options))

    async def delete_partner_account(
        self, account_uid: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deactivates and removes a customer's third-party billing account from the partner billing service. After
        deletion, GET requests will no longer return account information for the customer account UID.

        Args:
            account_uid: The unique identifier for the customer's billing account, supplied by the partner. Can be up to
                200 characters long with alphanumeric characters (A-Z, a-z, 0-9), hyphens, and periods.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully deleted the partner billing account

        Raises:
            ApiError: Authentication credentials are missing or invalid The requested resource was not found ``error``
                is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_partner_account(account_uid, request_options=request_options)
        )

    async def get_partner_account(
        self, account_uid: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Account:
        """Returns details about a customer's partner billing account, including the account type, domain, status,
        activation token, and scheduled end date if applicable.

        Args:
            account_uid: The unique identifier for the customer's billing account, supplied by the partner. Can be up to
                200 characters long with alphanumeric characters (A-Z, a-z, 0-9), hyphens, and periods.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully retrieved account details

        Raises:
            ApiError: Authentication credentials are missing or invalid The requested resource was not found ``error``
                is ``Error | RawError``."""
        return unwrap(await self._with_raw_response.get_partner_account(account_uid, request_options=request_options))

    async def update_partner_account(
        self,
        account_uid: str,
        body: UpdateAccountRequest | UpdateAccountRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Account:
        """Updates the date and time a customer's billing account is scheduled to be removed from the partner billing
        service. Use this endpoint to extend or shorten the billing period for a customer.

        Args:
            account_uid: The unique identifier for the customer's billing account, supplied by the partner. Can be up to
                200 characters long with alphanumeric characters (A-Z, a-z, 0-9), hyphens, and periods.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully updated account

        Raises:
            ApiError: Bad request due to invalid input Authentication credentials are missing or invalid The requested
                resource was not found ``error`` is ``Error | RawError``."""
        return unwrap(
            await self._with_raw_response.update_partner_account(account_uid, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncAccountsWithRawResponse:
        return self._with_raw_response


class AccountsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_partner_account(
        self,
        body: CreateAccountRequest | CreateAccountRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Account, CreatePartnerAccountErrorBody]:
        """Creates a new third-party partner billing account for a customer through the partner billing service. Returns
        the activation token used to create a partner billing link for the customer to complete provisioning. Append the
        activation token to a 1Password partnership redemption link to create the customer's partner billing link.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/partners/accounts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateAccountRequest | CreateAccountRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Account],
            error_mapper=create_partner_account_error_mapper,
            request_options=request_options,
        )

    def delete_partner_account(
        self, account_uid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeletePartnerAccountErrorBody]:
        """Deactivates and removes a customer's third-party billing account from the partner billing service. After
        deletion, GET requests will no longer return account information for the customer account UID.

        Args:
            account_uid: The unique identifier for the customer's billing account, supplied by the partner. Can be up to
                200 characters long with alphanumeric characters (A-Z, a-z, 0-9), hyphens, and periods.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/partners/accounts/{accountUid}"),
            path_params=[param[str]("accountUid", account_uid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=empty_response,
            error_mapper=delete_partner_account_error_mapper,
            request_options=request_options,
        )

    def get_partner_account(
        self, account_uid: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Account, GetPartnerAccountErrorBody]:
        """Returns details about a customer's partner billing account, including the account type, domain, status,
        activation token, and scheduled end date if applicable.

        Args:
            account_uid: The unique identifier for the customer's billing account, supplied by the partner. Can be up to
                200 characters long with alphanumeric characters (A-Z, a-z, 0-9), hyphens, and periods.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/partners/accounts/{accountUid}"),
            path_params=[param[str]("accountUid", account_uid)],
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Account],
            error_mapper=get_partner_account_error_mapper,
            request_options=request_options,
        )

    def update_partner_account(
        self,
        account_uid: str,
        body: UpdateAccountRequest | UpdateAccountRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Account, UpdatePartnerAccountErrorBody]:
        """Updates the date and time a customer's billing account is scheduled to be removed from the partner billing
        service. Use this endpoint to extend or shorten the billing period for a customer.

        Args:
            account_uid: The unique identifier for the customer's billing account, supplied by the partner. Can be up to
                200 characters long with alphanumeric characters (A-Z, a-z, 0-9), hyphens, and periods.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/partners/accounts/{accountUid}"),
            path_params=[param[str]("accountUid", account_uid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateAccountRequest | UpdateAccountRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[Account],
            error_mapper=update_partner_account_error_mapper,
            request_options=request_options,
        )


class AsyncAccountsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_partner_account(
        self,
        body: CreateAccountRequest | CreateAccountRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Account, CreatePartnerAccountErrorBody]:
        """Creates a new third-party partner billing account for a customer through the partner billing service. Returns
        the activation token used to create a partner billing link for the customer to complete provisioning. Append the
        activation token to a 1Password partnership redemption link to create the customer's partner billing link.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/partners/accounts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[CreateAccountRequest | CreateAccountRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Account],
            error_mapper=create_partner_account_error_mapper,
            request_options=request_options,
        )

    async def delete_partner_account(
        self, account_uid: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeletePartnerAccountErrorBody]:
        """Deactivates and removes a customer's third-party billing account from the partner billing service. After
        deletion, GET requests will no longer return account information for the customer account UID.

        Args:
            account_uid: The unique identifier for the customer's billing account, supplied by the partner. Can be up to
                200 characters long with alphanumeric characters (A-Z, a-z, 0-9), hyphens, and periods.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/partners/accounts/{accountUid}"),
            path_params=[param[str]("accountUid", account_uid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_empty_response,
            error_mapper=delete_partner_account_error_mapper,
            request_options=request_options,
        )

    async def get_partner_account(
        self, account_uid: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Account, GetPartnerAccountErrorBody]:
        """Returns details about a customer's partner billing account, including the account type, domain, status,
        activation token, and scheduled end date if applicable.

        Args:
            account_uid: The unique identifier for the customer's billing account, supplied by the partner. Can be up to
                200 characters long with alphanumeric characters (A-Z, a-z, 0-9), hyphens, and periods.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/partners/accounts/{accountUid}"),
            path_params=[param[str]("accountUid", account_uid)],
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Account],
            error_mapper=get_partner_account_error_mapper,
            request_options=request_options,
        )

    async def update_partner_account(
        self,
        account_uid: str,
        body: UpdateAccountRequest | UpdateAccountRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Account, UpdatePartnerAccountErrorBody]:
        """Updates the date and time a customer's billing account is scheduled to be removed from the partner billing
        service. Use this endpoint to extend or shorten the billing period for a customer.

        Args:
            account_uid: The unique identifier for the customer's billing account, supplied by the partner. Can be up to
                200 characters long with alphanumeric characters (A-Z, a-z, 0-9), hyphens, and periods.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/partners/accounts/{accountUid}"),
            path_params=[param[str]("accountUid", account_uid)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[UpdateAccountRequest | UpdateAccountRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[Account],
            error_mapper=update_partner_account_error_mapper,
            request_options=request_options,
        )
