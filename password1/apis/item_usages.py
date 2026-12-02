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
from ..errors.list_item_usages_v2_error import ListItemUsagesV2ErrorBody, list_item_usages_v2_error_mapper
from ..models.event_request import EventRequest, EventRequestDict
from ..models.item_usage_response import ItemUsageResponse
from ..server.server import Server


class ItemUsages:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ItemUsagesWithRawResponse(client, server, auth)

    def list_item_usages_v2(
        self, body: EventRequest | EventRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ItemUsageResponse:
        """Returns information about items in shared vaults that have been modified, accessed, or used. Each record
        includes the name and IP address of the user who accessed the item, when the item was accessed, the action
        performed, the vault where the item is stored, and item details. The request must include either a cursor from a
        previous response or a ResetCursor object with a start time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully retrieved item usages

        Raises:
            ApiError: Authentication credentials are missing or invalid Rate limit exceeded ``error`` is
                ``Error1PasswordEventsAuditEventsApi | RawError``."""
        return unwrap(self._with_raw_response.list_item_usages_v2(body, request_options=request_options))

    @property
    def with_raw_response(self) -> ItemUsagesWithRawResponse:
        return self._with_raw_response


class AsyncItemUsages:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncItemUsagesWithRawResponse(client, server, auth)

    async def list_item_usages_v2(
        self, body: EventRequest | EventRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ItemUsageResponse:
        """Returns information about items in shared vaults that have been modified, accessed, or used. Each record
        includes the name and IP address of the user who accessed the item, when the item was accessed, the action
        performed, the vault where the item is stored, and item details. The request must include either a cursor from a
        previous response or a ResetCursor object with a start time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully retrieved item usages

        Raises:
            ApiError: Authentication credentials are missing or invalid Rate limit exceeded ``error`` is
                ``Error1PasswordEventsAuditEventsApi | RawError``."""
        return unwrap(await self._with_raw_response.list_item_usages_v2(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncItemUsagesWithRawResponse:
        return self._with_raw_response


class ItemUsagesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def list_item_usages_v2(
        self, body: EventRequest | EventRequestDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ItemUsageResponse, ListItemUsagesV2ErrorBody]:
        """Returns information about items in shared vaults that have been modified, accessed, or used. Each record
        includes the name and IP address of the user who accessed the item, when the item was accessed, the action
        performed, the vault where the item is stored, and item details. The request must include either a cursor from a
        previous response or a ResetCursor object with a start time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_1_password_events_audit_events_api("/api/v2/itemusages"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EventRequest | EventRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=json_decoder[ItemUsageResponse],
            error_mapper=list_item_usages_v2_error_mapper,
            request_options=request_options,
        )


class AsyncItemUsagesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def list_item_usages_v2(
        self, body: EventRequest | EventRequestDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ItemUsageResponse, ListItemUsagesV2ErrorBody]:
        """Returns information about items in shared vaults that have been modified, accessed, or used. Each record
        includes the name and IP address of the user who accessed the item, when the item was accessed, the action
        performed, the vault where the item is stored, and item details. The request must include either a cursor from a
        previous response or a ResetCursor object with a start time.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_1_password_events_audit_events_api("/api/v2/itemusages"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[EventRequest | EventRequestDict](body),
            auth_scheme=self._auth.bearer_auth,
            decoder=async_json_decoder[ItemUsageResponse],
            error_mapper=list_item_usages_v2_error_mapper,
            request_options=request_options,
        )
