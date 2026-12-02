from __future__ import annotations

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    async_json_decoder,
    async_text_decoder,
    json_decoder,
    raw_error_response,
    text_decoder,
    unwrap,
)
from ..models.server_health import ServerHealth
from ..server.server import Server


class Health:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = HealthWithRawResponse(client, server)

    def get_health(self, *, request_options: RequestOptionsOrDict | None = None) -> ServerHealth:
        """Returns detailed information about the state of the Connect server and its service dependencies, including
        the 1Password service connectivity status.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Server is healthy

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_health(request_options=request_options))

    def get_heartbeat(self, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Returns a simple response to indicate that the Connect server is active and responding to requests. This
        endpoint does not require authentication.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Server is active

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_heartbeat(request_options=request_options))

    @property
    def with_raw_response(self) -> HealthWithRawResponse:
        return self._with_raw_response


class AsyncHealth:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncHealthWithRawResponse(client, server)

    async def get_health(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> ServerHealth:
        """Returns detailed information about the state of the Connect server and its service dependencies, including
        the 1Password service connectivity status.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Server is healthy

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_health(request_options=request_options))

    async def get_heartbeat(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> str:
        """Returns a simple response to indicate that the Connect server is active and responding to requests. This
        endpoint does not require authentication.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Server is active

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_heartbeat(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncHealthWithRawResponse:
        return self._with_raw_response


class HealthWithRawResponse(BaseRawResponse[RawClient, Server]):
    def get_health(self, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ServerHealth, RawError]:
        """Returns detailed information about the state of the Connect server and its service dependencies, including
        the 1Password service connectivity status.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_1_password_connect_server_activity_api("/health"),
            decoder=json_decoder[ServerHealth],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_heartbeat(self, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, RawError]:
        """Returns a simple response to indicate that the Connect server is active and responding to requests. This
        endpoint does not require authentication.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_1_password_connect_server_activity_api("/heartbeat"),
            decoder=text_decoder[str],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncHealthWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def get_health(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ServerHealth, RawError]:
        """Returns detailed information about the state of the Connect server and its service dependencies, including
        the 1Password service connectivity status.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_1_password_connect_server_activity_api("/health"),
            decoder=async_json_decoder[ServerHealth],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_heartbeat(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, RawError]:
        """Returns a simple response to indicate that the Connect server is active and responding to requests. This
        endpoint does not require authentication.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_1_password_connect_server_activity_api("/heartbeat"),
            decoder=async_text_decoder[str],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
