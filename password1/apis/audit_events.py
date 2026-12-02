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
from ..errors.list_audit_events_v2_error import ListAuditEventsV2ErrorBody, list_audit_events_v2_error_mapper
from ..models.audit_event_response import AuditEventResponse
from ..models.event_request import EventRequest, EventRequestDict
from ..server.server import Server


class AuditEvents:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AuditEventsWithRawResponse(client, server, auth)

    def list_audit_events_v2(
        self, body: EventRequest | EventRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> AuditEventResponse:
        """Returns information about actions performed by team members within a 1Password account. Each record includes
        when an action was performed and by whom, along with details about the type and object of the action. The
        request must include either a cursor from a previous response or a ResetCursor object with a start time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully retrieved audit events

        Raises:
            ApiError: Authentication credentials are missing or invalid Rate limit exceeded ``error`` is
                ``Error1PasswordEventsAuditEventsApi | RawError``."""
        return unwrap(self._with_raw_response.list_audit_events_v2(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AuditEventsWithRawResponse:
        return self._with_raw_response


class AsyncAuditEvents:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAuditEventsWithRawResponse(client, server, auth)

    async def list_audit_events_v2(
        self, body: EventRequest | EventRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> AuditEventResponse:
        """Returns information about actions performed by team members within a 1Password account. Each record includes
        when an action was performed and by whom, along with details about the type and object of the action. The
        request must include either a cursor from a previous response or a ResetCursor object with a start time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully retrieved audit events

        Raises:
            ApiError: Authentication credentials are missing or invalid Rate limit exceeded ``error`` is
                ``Error1PasswordEventsAuditEventsApi | RawError``."""
        return unwrap(await self._with_raw_response.list_audit_events_v2(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAuditEventsWithRawResponse:
        return self._with_raw_response


class AuditEventsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_audit_events_v2(
        self, body: EventRequest | EventRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[AuditEventResponse, ListAuditEventsV2ErrorBody]:
        """Returns information about actions performed by team members within a 1Password account. Each record includes
        when an action was performed and by whom, along with details about the type and object of the action. The
        request must include either a cursor from a previous response or a ResetCursor object with a start time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_1_password_events_audit_events_api("/api/v2/auditevents"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EventRequest | EventRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[AuditEventResponse],
            error_mapper=list_audit_events_v2_error_mapper,
            request_options=request_options,
        )


class AsyncAuditEventsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_audit_events_v2(
        self, body: EventRequest | EventRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[AuditEventResponse, ListAuditEventsV2ErrorBody]:
        """Returns information about actions performed by team members within a 1Password account. Each record includes
        when an action was performed and by whom, along with details about the type and object of the action. The
        request must include either a cursor from a previous response or a ResetCursor object with a start time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_1_password_events_audit_events_api("/api/v2/auditevents"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EventRequest | EventRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[AuditEventResponse],
            error_mapper=list_audit_events_v2_error_mapper,
            request_options=request_options,
        )
