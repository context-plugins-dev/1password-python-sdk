from __future__ import annotations

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    async_text_decoder,
    raw_error_response,
    text_decoder,
    unwrap,
)
from ..server.server import Server


class Metrics:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = MetricsWithRawResponse(client, server)

    def get_prometheus_metrics(self, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """See Prometheus documentation for a complete data model.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully returned Prometheus metrics

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_prometheus_metrics(request_options=request_options))

    @property
    def with_raw_response(self) -> MetricsWithRawResponse:
        return self._with_raw_response


class AsyncMetrics:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncMetricsWithRawResponse(client, server)

    async def get_prometheus_metrics(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> str:
        """See Prometheus documentation for a complete data model.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully returned Prometheus metrics

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_prometheus_metrics(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncMetricsWithRawResponse:
        return self._with_raw_response


class MetricsWithRawResponse(BaseRawResponse[RawClient, Server]):
    def get_prometheus_metrics(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, RawError]:
        """See Prometheus documentation for a complete data model.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.secondary_1_password_connect_health_api("/metrics"),
            decoder=text_decoder[str],
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncMetricsWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def get_prometheus_metrics(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, RawError]:
        """See Prometheus documentation for a complete data model.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.secondary_1_password_connect_health_api("/metrics"),
            decoder=async_text_decoder[str],
            error_mapper=raw_error_response,
            request_options=request_options,
        )
