from __future__ import annotations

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
    unwrap,
)
from ..errors.introspect_token_error import IntrospectTokenErrorBody, introspect_token_error_mapper
from ..models.token_introspection import TokenIntrospection
from ..server.server import Server


class Introspection:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IntrospectionWithRawResponse(client, server, auth)

    def introspect_token(self, *, request_options: RequestOptionsOrDict | None = None) -> TokenIntrospection:
        """Returns information about the token used for authentication, including its UUID, features, and the account it
        belongs to.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully retrieved token information

        Raises:
            ApiError: Authentication credentials are missing or invalid ``error`` is
                ``Error1PasswordEventsAuditEventsApi | RawError``."""
        return unwrap(self._with_raw_response.introspect_token(request_options=request_options))

    @property
    def with_raw_response(self) -> IntrospectionWithRawResponse:
        return self._with_raw_response


class AsyncIntrospection:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIntrospectionWithRawResponse(client, server, auth)

    async def introspect_token(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> TokenIntrospection:
        """Returns information about the token used for authentication, including its UUID, features, and the account it
        belongs to.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully retrieved token information

        Raises:
            ApiError: Authentication credentials are missing or invalid ``error`` is
                ``Error1PasswordEventsAuditEventsApi | RawError``."""
        return unwrap(await self._with_raw_response.introspect_token(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncIntrospectionWithRawResponse:
        return self._with_raw_response


class IntrospectionWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def introspect_token(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[TokenIntrospection, IntrospectTokenErrorBody]:
        """Returns information about the token used for authentication, including its UUID, features, and the account it
        belongs to.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_1_password_events_audit_events_api("/api/v1/introspect"),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[TokenIntrospection],
            error_mapper=introspect_token_error_mapper,
            request_options=request_options,
        )


class AsyncIntrospectionWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def introspect_token(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[TokenIntrospection, IntrospectTokenErrorBody]:
        """Returns information about the token used for authentication, including its UUID, features, and the account it
        belongs to.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_1_password_events_audit_events_api("/api/v1/introspect"),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[TokenIntrospection],
            error_mapper=introspect_token_error_mapper,
            request_options=request_options,
        )
