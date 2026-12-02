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
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.list_sign_in_attempts_v2_error import ListSignInAttemptsV2ErrorBody, list_sign_in_attempts_v2_error_mapper
from ..models.event_request import EventRequest, EventRequestDict
from ..models.sign_in_attempt_response import SignInAttemptResponse
from ..server.server import Server


class SignInAttempts:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = SignInAttemptsWithRawResponse(client, server, auth)

    def list_sign_in_attempts_v2(
        self, body: EventRequest | EventRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> SignInAttemptResponse:
        """Returns information about sign-in attempts to 1Password accounts. Each record includes the name and IP
        address of the user who attempted to sign in, when the attempt was made, the type of sign-in, the country, and
        for failed attempts the cause of failure. The request must include either a cursor from a previous response or a
        ResetCursor object with a start time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully retrieved sign-in attempts

        Raises:
            ApiError: Authentication credentials are missing or invalid Rate limit exceeded ``error`` is
                ``Error1PasswordEventsAuditEventsApi | RawError``."""
        return unwrap(self._with_raw_response.list_sign_in_attempts_v2(body, request_options=request_options))

    @property
    def with_raw_response(self) -> SignInAttemptsWithRawResponse:
        return self._with_raw_response


class AsyncSignInAttempts:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncSignInAttemptsWithRawResponse(client, server, auth)

    async def list_sign_in_attempts_v2(
        self, body: EventRequest | EventRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> SignInAttemptResponse:
        """Returns information about sign-in attempts to 1Password accounts. Each record includes the name and IP
        address of the user who attempted to sign in, when the attempt was made, the type of sign-in, the country, and
        for failed attempts the cause of failure. The request must include either a cursor from a previous response or a
        ResetCursor object with a start time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully retrieved sign-in attempts

        Raises:
            ApiError: Authentication credentials are missing or invalid Rate limit exceeded ``error`` is
                ``Error1PasswordEventsAuditEventsApi | RawError``."""
        return unwrap(await self._with_raw_response.list_sign_in_attempts_v2(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSignInAttemptsWithRawResponse:
        return self._with_raw_response


class SignInAttemptsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_sign_in_attempts_v2(
        self, body: EventRequest | EventRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[SignInAttemptResponse, ListSignInAttemptsV2ErrorBody]:
        """Returns information about sign-in attempts to 1Password accounts. Each record includes the name and IP
        address of the user who attempted to sign in, when the attempt was made, the type of sign-in, the country, and
        for failed attempts the cause of failure. The request must include either a cursor from a previous response or a
        ResetCursor object with a start time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_1_password_events_audit_events_api("/api/v2/signinattempts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EventRequest | EventRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[SignInAttemptResponse],
            error_mapper=list_sign_in_attempts_v2_error_mapper,
            request_options=request_options,
        )


class AsyncSignInAttemptsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_sign_in_attempts_v2(
        self, body: EventRequest | EventRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[SignInAttemptResponse, ListSignInAttemptsV2ErrorBody]:
        """Returns information about sign-in attempts to 1Password accounts. Each record includes the name and IP
        address of the user who attempted to sign in, when the attempt was made, the type of sign-in, the country, and
        for failed attempts the cause of failure. The request must include either a cursor from a previous response or a
        ResetCursor object with a start time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_1_password_events_audit_events_api("/api/v2/signinattempts"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EventRequest | EventRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[SignInAttemptResponse],
            error_mapper=list_sign_in_attempts_v2_error_mapper,
            request_options=request_options,
        )
