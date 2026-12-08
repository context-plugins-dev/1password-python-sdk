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
    param,
    unwrap,
)
from ..errors.get_api_activity_error import GetApiActivityErrorBody, get_api_activity_error_mapper
from ..errors.list_activity_error import ListActivityErrorBody, list_activity_error_mapper
from ..models.api_request import ApiRequest
from ..server.server import Server


class Activity:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ActivityWithRawResponse(client, server, auth)

    def get_api_activity(
        self, *, limit: int | None = 50, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None
    ) -> list[ApiRequest]:
        """Send a ``GET`` request.

        Args:
            limit: How many API Events should be retrieved in a single request.
            offset: How far into the collection of API Events should the response start
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Invalid or missing token ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            self._with_raw_response.get_api_activity(limit=limit, offset=offset, request_options=request_options)
        )

    def list_activity(
        self, *, limit: int | None = 50, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None
    ) -> list[ApiRequest]:
        """Returns a list of API requests that have been made to the Connect server. Each activity entry includes the
        request method, path, timestamp, and result status.

        Args:
            limit: Maximum number of activity records to return.
            offset: Number of activity records to skip before returning results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully retrieved activity log

        Raises:
            ApiError: Authentication credentials are missing or invalid ``error`` is ``Error1PasswordConnectActivityApi
                | RawError``."""
        return unwrap(
            self._with_raw_response.list_activity(limit=limit, offset=offset, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ActivityWithRawResponse:
        return self._with_raw_response


class AsyncActivity:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncActivityWithRawResponse(client, server, auth)

    async def get_api_activity(
        self,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ApiRequest]:
        """Send a ``GET`` request.

        Args:
            limit: How many API Events should be retrieved in a single request.
            offset: How far into the collection of API Events should the response start
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Invalid or missing token ``error`` is ``ErrorResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.get_api_activity(limit=limit, offset=offset, request_options=request_options)
        )

    async def list_activity(
        self,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ApiRequest]:
        """Returns a list of API requests that have been made to the Connect server. Each activity entry includes the
        request method, path, timestamp, and result status.

        Args:
            limit: Maximum number of activity records to return.
            offset: Number of activity records to skip before returning results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Successfully retrieved activity log

        Raises:
            ApiError: Authentication credentials are missing or invalid ``error`` is ``Error1PasswordConnectActivityApi
                | RawError``."""
        return unwrap(
            await self._with_raw_response.list_activity(limit=limit, offset=offset, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncActivityWithRawResponse:
        return self._with_raw_response


class ActivityWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_api_activity(
        self, *, limit: int | None = 50, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ApiRequest], GetApiActivityErrorBody]:
        """Send a ``GET`` request.

        Args:
            limit: How many API Events should be retrieved in a single request.
            offset: How far into the collection of API Events should the response start
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_1_password_connect_activity_api("/activity"),
            query_params=[param[int | None]("limit", limit), param[int | None]("offset", offset)],
            auth_scheme=self._auth.connect_token,
            decoder=json_decoder[list[ApiRequest]],
            error_mapper=get_api_activity_error_mapper,
            request_options=request_options,
        )

    def list_activity(
        self, *, limit: int | None = 50, offset: int | None = 0, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ApiRequest], ListActivityErrorBody]:
        """Returns a list of API requests that have been made to the Connect server. Each activity entry includes the
        request method, path, timestamp, and result status.

        Args:
            limit: Maximum number of activity records to return.
            offset: Number of activity records to skip before returning results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_1_password_connect_activity_api("/v1/activity"),
            query_params=[param[int | None]("limit", limit), param[int | None]("offset", offset)],
            decoder=json_decoder[list[ApiRequest]],
            error_mapper=list_activity_error_mapper,
            request_options=request_options,
        )


class AsyncActivityWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_api_activity(
        self,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ApiRequest], GetApiActivityErrorBody]:
        """Send a ``GET`` request.

        Args:
            limit: How many API Events should be retrieved in a single request.
            offset: How far into the collection of API Events should the response start
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_1_password_connect_activity_api("/activity"),
            query_params=[param[int | None]("limit", limit), param[int | None]("offset", offset)],
            auth_scheme=self._auth.connect_token,
            decoder=async_json_decoder[list[ApiRequest]],
            error_mapper=get_api_activity_error_mapper,
            request_options=request_options,
        )

    async def list_activity(
        self,
        *,
        limit: int | None = 50,
        offset: int | None = 0,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ApiRequest], ListActivityErrorBody]:
        """Returns a list of API requests that have been made to the Connect server. Each activity entry includes the
        request method, path, timestamp, and result status.

        Args:
            limit: Maximum number of activity records to return.
            offset: Number of activity records to skip before returning results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_1_password_connect_activity_api("/v1/activity"),
            query_params=[param[int | None]("limit", limit), param[int | None]("offset", offset)],
            decoder=async_json_decoder[list[ApiRequest]],
            error_mapper=list_activity_error_mapper,
            request_options=request_options,
        )
