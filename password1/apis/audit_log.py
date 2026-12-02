from __future__ import annotations

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RequestOptionsOrDict,
    RFC3339DateTime,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_api_audit_v1_logs_error import GetApiAuditV1LogsErrorBody, get_api_audit_v1_logs_error_mapper
from ..models.log_events import LogEvents
from ..server.server import Server


class AuditLog:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = AuditLogWithRawResponse(client, server)

    def get_api_audit_v1_logs(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> LogEvents:
        """Returns audit log events for your organization, oldest first.

        The audit log is a continuous, append-only stream. Pagination is cursor-based but differs from the rest of the
        SaaS Manager API: the response's ``next`` field (and the ``link`` response header, ``rel="next"``) always
        returns a cursor URL — even on the last page — so you can keep following it to receive new events as they are
        written. Page until no further ``results`` are returned, then poll the same ``next`` URL periodically to pick up
        new events.

        Narrow results with ``since``/``until`` (a time window — by default the last 7 days), a SCIM-style ``filter``
        (all operators except ``[ ]``), or a free-text ``q`` query (matches the actor/target name, target email, and
        exactly matches event ID, event type, target ID and target type). Use ``sortOrder=DESCENDING`` to return newest
        events first. ``limit`` defaults to 100 (maximum 1000).

        Args:
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``actor.alternateId``, ``actor.detail``, ``actor.displayName``, ``actor.id``,
                ``actor.type``, ``client.ipAddress``, ``details``, ``eventType``, ``target.alternateId``,
                ``target.displayName``, ``target.id``, ``target.type`` - **number:** ``id``, ``uuid`` - **date:**
                ``published`` **Filter examples** - ``eventType eq "employee_login_success"`` — Successful login events
                - ``eventType sw "integration_"`` — All integration-related events - ``actor.alternateId eq
                "john.doe@example.com"`` — Events performed by this user - ``target.type eq "CustomerApp"`` — Events
                whose target is an application - ``client.ipAddress eq "142.214.38.15"`` — Events originating from this
                IP address - ``published ge "2024-01-01"`` — Events published on or after 1 Jan 2024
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
            ApiError: Bad Request ``error`` is ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(
            self._with_raw_response.get_api_audit_v1_logs(
                filter_=filter_,
                q=q,
                since=since,
                until=until,
                after=after,
                limit=limit,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AuditLogWithRawResponse:
        return self._with_raw_response


class AsyncAuditLog:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncAuditLogWithRawResponse(client, server)

    async def get_api_audit_v1_logs(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> LogEvents:
        """Returns audit log events for your organization, oldest first.

        The audit log is a continuous, append-only stream. Pagination is cursor-based but differs from the rest of the
        SaaS Manager API: the response's ``next`` field (and the ``link`` response header, ``rel="next"``) always
        returns a cursor URL — even on the last page — so you can keep following it to receive new events as they are
        written. Page until no further ``results`` are returned, then poll the same ``next`` URL periodically to pick up
        new events.

        Narrow results with ``since``/``until`` (a time window — by default the last 7 days), a SCIM-style ``filter``
        (all operators except ``[ ]``), or a free-text ``q`` query (matches the actor/target name, target email, and
        exactly matches event ID, event type, target ID and target type). Use ``sortOrder=DESCENDING`` to return newest
        events first. ``limit`` defaults to 100 (maximum 1000).

        Args:
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``actor.alternateId``, ``actor.detail``, ``actor.displayName``, ``actor.id``,
                ``actor.type``, ``client.ipAddress``, ``details``, ``eventType``, ``target.alternateId``,
                ``target.displayName``, ``target.id``, ``target.type`` - **number:** ``id``, ``uuid`` - **date:**
                ``published`` **Filter examples** - ``eventType eq "employee_login_success"`` — Successful login events
                - ``eventType sw "integration_"`` — All integration-related events - ``actor.alternateId eq
                "john.doe@example.com"`` — Events performed by this user - ``target.type eq "CustomerApp"`` — Events
                whose target is an application - ``client.ipAddress eq "142.214.38.15"`` — Events originating from this
                IP address - ``published ge "2024-01-01"`` — Events published on or after 1 Jan 2024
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
            ApiError: Bad Request ``error`` is ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(
            await self._with_raw_response.get_api_audit_v1_logs(
                filter_=filter_,
                q=q,
                since=since,
                until=until,
                after=after,
                limit=limit,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAuditLogWithRawResponse:
        return self._with_raw_response


class AuditLogWithRawResponse(BaseRawResponse[RawClient, Server]):
    def get_api_audit_v1_logs(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[LogEvents, GetApiAuditV1LogsErrorBody]:
        """Returns audit log events for your organization, oldest first.

        The audit log is a continuous, append-only stream. Pagination is cursor-based but differs from the rest of the
        SaaS Manager API: the response's ``next`` field (and the ``link`` response header, ``rel="next"``) always
        returns a cursor URL — even on the last page — so you can keep following it to receive new events as they are
        written. Page until no further ``results`` are returned, then poll the same ``next`` URL periodically to pick up
        new events.

        Narrow results with ``since``/``until`` (a time window — by default the last 7 days), a SCIM-style ``filter``
        (all operators except ``[ ]``), or a free-text ``q`` query (matches the actor/target name, target email, and
        exactly matches event ID, event type, target ID and target type). Use ``sortOrder=DESCENDING`` to return newest
        events first. ``limit`` defaults to 100 (maximum 1000).

        Args:
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``actor.alternateId``, ``actor.detail``, ``actor.displayName``, ``actor.id``,
                ``actor.type``, ``client.ipAddress``, ``details``, ``eventType``, ``target.alternateId``,
                ``target.displayName``, ``target.id``, ``target.type`` - **number:** ``id``, ``uuid`` - **date:**
                ``published`` **Filter examples** - ``eventType eq "employee_login_success"`` — Successful login events
                - ``eventType sw "integration_"`` — All integration-related events - ``actor.alternateId eq
                "john.doe@example.com"`` — Events performed by this user - ``target.type eq "CustomerApp"`` — Events
                whose target is an application - ``client.ipAddress eq "142.214.38.15"`` — Events originating from this
                IP address - ``published ge "2024-01-01"`` — Events published on or after 1 Jan 2024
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
            url_template=self._server.default_saa_s_manager_applications_api("/api/audit/v1/logs"),
            query_params=[
                param[str | None]("filter", filter_),
                param[str | None]("q", q),
                param[RFC3339DateTime | None]("since", since),
                param[RFC3339DateTime | None]("until", until),
                param[str | None]("after", after),
                param[int | None]("limit", limit),
            ],
            decoder=json_decoder[LogEvents],
            error_mapper=get_api_audit_v1_logs_error_mapper,
            request_options=request_options,
        )


class AsyncAuditLogWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def get_api_audit_v1_logs(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[LogEvents, GetApiAuditV1LogsErrorBody]:
        """Returns audit log events for your organization, oldest first.

        The audit log is a continuous, append-only stream. Pagination is cursor-based but differs from the rest of the
        SaaS Manager API: the response's ``next`` field (and the ``link`` response header, ``rel="next"``) always
        returns a cursor URL — even on the last page — so you can keep following it to receive new events as they are
        written. Page until no further ``results`` are returned, then poll the same ``next`` URL periodically to pick up
        new events.

        Narrow results with ``since``/``until`` (a time window — by default the last 7 days), a SCIM-style ``filter``
        (all operators except ``[ ]``), or a free-text ``q`` query (matches the actor/target name, target email, and
        exactly matches event ID, event type, target ID and target type). Use ``sortOrder=DESCENDING`` to return newest
        events first. ``limit`` defaults to 100 (maximum 1000).

        Args:
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``actor.alternateId``, ``actor.detail``, ``actor.displayName``, ``actor.id``,
                ``actor.type``, ``client.ipAddress``, ``details``, ``eventType``, ``target.alternateId``,
                ``target.displayName``, ``target.id``, ``target.type`` - **number:** ``id``, ``uuid`` - **date:**
                ``published`` **Filter examples** - ``eventType eq "employee_login_success"`` — Successful login events
                - ``eventType sw "integration_"`` — All integration-related events - ``actor.alternateId eq
                "john.doe@example.com"`` — Events performed by this user - ``target.type eq "CustomerApp"`` — Events
                whose target is an application - ``client.ipAddress eq "142.214.38.15"`` — Events originating from this
                IP address - ``published ge "2024-01-01"`` — Events published on or after 1 Jan 2024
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
            url_template=self._server.default_saa_s_manager_applications_api("/api/audit/v1/logs"),
            query_params=[
                param[str | None]("filter", filter_),
                param[str | None]("q", q),
                param[RFC3339DateTime | None]("since", since),
                param[RFC3339DateTime | None]("until", until),
                param[str | None]("after", after),
                param[int | None]("limit", limit),
            ],
            decoder=async_json_decoder[LogEvents],
            error_mapper=get_api_audit_v1_logs_error_mapper,
            request_options=request_options,
        )
