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
    async_json_decoder,
    for_scopes,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.get_api_apps_v1_by_app_id_error import (
    GetApiAppsV1ByAppIdErrorBody,
    get_api_apps_v1_by_app_id_error_mapper,
)
from ..errors.get_api_apps_v1_by_app_id_users_error import (
    GetApiAppsV1ByAppIdUsersErrorBody,
    get_api_apps_v1_by_app_id_users_error_mapper,
)
from ..errors.get_api_apps_v1_categories_error import (
    GetApiAppsV1CategoriesErrorBody,
    get_api_apps_v1_categories_error_mapper,
)
from ..errors.get_api_apps_v1_customfields_error import (
    GetApiAppsV1CustomfieldsErrorBody,
    get_api_apps_v1_customfields_error_mapper,
)
from ..errors.get_api_apps_v1_error import GetApiAppsV1ErrorBody, get_api_apps_v1_error_mapper
from ..errors.patch_api_apps_v1_by_id_error import PatchApiAppsV1ByIdErrorBody, patch_api_apps_v1_by_id_error_mapper
from ..errors.post_api_apps_v1_error import PostApiAppsV1ErrorBody, post_api_apps_v1_error_mapper
from ..models.app import App
from ..models.app_patch import AppPatch, AppPatchDict
from ..models.app_post import AppPost, AppPostDict
from ..models.customer_app_field_page import CustomerAppFieldPage
from ..models.customer_app_page import CustomerAppPage
from ..models.customer_app_user_page import CustomerAppUserPage
from ..models.hierarchical_tag import HierarchicalTag
from ..server.server import Server


class Applications:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ApplicationsWithRawResponse(client, server, auth)

    def get_api_apps_v1(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CustomerAppPage:
        """Returns a paginated list of the applications in your organization. Use ``filter`` and ``q`` to narrow the
        results, and follow the ``next`` link (also provided in the ``link`` response header) to page through large
        result sets.

        **Required scope:** ``Apps.Read`` (Read-only access to applications)

        Args:
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``createdBy.email``, ``createdBy.name``, ``createdBy.userId``, ``description``,
                ``id``, ``instanceName``, ``licenses[name]``, ``logoUrl``, ``mainCategory.id``, ``mainCategory.name``,
                ``name``, ``otherCategories[id]``, ``otherCategories[name]``, ``riskLevel``, ``signOnUrl``, ``status``,
                ``vendor.id``, ``vendor.name`` - **date:** ``createdDtm``, ``lastModifiedDtm``,
                ``licenses[lastModifiedDtm]``, ``licenses[renewalDate]``, ``licenses[startDate]``,
                ``licenses[terminatedDate]`` - **boolean:** ``deleted`` - **custom fields:** ``customFields.<name>``
                **Filter examples** - ``name eq "Zoom"`` — The application named Zoom - ``name sw "Bam"`` — Applications
                whose name starts with "Bam", e.g. BambooHR - ``vendor.name eq "Microsoft"`` — Applications whose vendor
                is Microsoft - ``licenses[renewalDate ge "2022-01-01"]`` — Applications with a license that renews on or
                after 1 Jan 2022 - ``not (licenses[name] pr)`` — Applications with no license plans - ``lastModifiedDtm
                ge "2021-06-01"`` — Applications modified on or after 1 Jun 2021 - ``deleted eq true`` — Show deleted
                applications (excluded by default)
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
            self._with_raw_response.get_api_apps_v1(
                filter_=filter_,
                q=q,
                since=since,
                until=until,
                after=after,
                limit=limit,
                request_options=request_options,
            ),
        )

    def get_api_apps_v1_by_app_id(self, app_id: str, *, request_options: RequestOptionsOrDict | None = None) -> App:
        """Fetches a single application (a managed SaaS app in your organization) by its ID.

        **Required scope:** ``Apps.Read`` (Read-only access to applications)

        Args:
            app_id: The application's SaaS Manager ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi |
                RawError``."""
        return unwrap(self._with_raw_response.get_api_apps_v1_by_app_id(app_id, request_options=request_options))

    def get_api_apps_v1_by_app_id_users(
        self,
        app_id: str,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CustomerAppUserPage:
        """Returns a paginated list of the accounts (users) on a given application. Follow the ``next`` link to page
        through large result sets.

        **Required scope:** ``Apps.Users.Read`` (Read-only access to application accounts)

        Args:
            app_id: Value sent with the request.
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``email``, ``id``, ``name``, ``status`` - **date:** ``lastLoginDtm``,
                ``lastModifiedDtm`` - **boolean:** ``deleted`` **Filter examples** - ``status eq "Active"`` — Accounts
                that are currently active - ``email co "@example.com"`` — Accounts with an example.com email address -
                ``lastLoginDtm ge "2024-01-01"`` — Accounts that logged in on or after 1 Jan 2024 - ``not (lastLoginDtm
                pr)`` — Accounts that have never logged in - ``deleted eq true`` — Show deleted accounts (excluded by
                default)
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
            self._with_raw_response.get_api_apps_v1_by_app_id_users(
                app_id,
                filter_=filter_,
                q=q,
                since=since,
                until=until,
                after=after,
                limit=limit,
                request_options=request_options,
            ),
        )

    def get_api_apps_v1_categories(self, *, request_options: RequestOptionsOrDict | None = None) -> HierarchicalTag:
        """Returns the application category tags as a nested hierarchy.

        **Required scope:** ``Apps.Read`` (Read-only access to applications)

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Unauthorized Forbidden ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_api_apps_v1_categories(request_options=request_options))

    def get_api_apps_v1_customfields(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CustomerAppFieldPage:
        """Returns the application custom fields defined for your organization. Use the field ``lookupKey`` values as
        the keys of the ``customFields`` object when creating or updating an application.

        **Required scope:** ``Apps.Read`` (Read-only access to applications)

        Args:
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource.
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
            ApiError: Unauthorized Forbidden ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_api_apps_v1_customfields(
                filter_=filter_,
                q=q,
                since=since,
                until=until,
                after=after,
                limit=limit,
                request_options=request_options,
            ),
        )

    def patch_api_apps_v1_by_id(
        self, id_: str, body: AppPatch | AppPatchDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> App:
        """Partially updates an application: only the fields present in the request body are changed. Omitting a field
        leaves it untouched, whereas sending an explicit ``null`` clears it. At least one field must be supplied.

        **Required scope:** ``Apps.Write`` (Write access to applications)

        Args:
            id_: The application's SaaS Manager ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi |
                RawError``."""
        return unwrap(self._with_raw_response.patch_api_apps_v1_by_id(id_, body, request_options=request_options))

    def post_api_apps_v1(
        self, body: AppPost | AppPostDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> App:
        """Adds a managed application to your organization. Identify the underlying app with either ``globalAppId`` or
        ``globalAppName`` (exactly one is required). When supplying a name that does not match an app in the global
        catalog, supply ``vendorName`` and a new local vendor is created. Returns 409 if the application already exists.

        **Required scope:** ``Apps.Write`` (Write access to applications)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created

        Raises:
            ApiError: Bad Request Conflict Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi |
                RawError``."""
        return unwrap(self._with_raw_response.post_api_apps_v1(body, request_options=request_options))

    @property
    def with_raw_response(self) -> ApplicationsWithRawResponse:
        return self._with_raw_response


class AsyncApplications:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncApplicationsWithRawResponse(client, server, auth)

    async def get_api_apps_v1(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CustomerAppPage:
        """Returns a paginated list of the applications in your organization. Use ``filter`` and ``q`` to narrow the
        results, and follow the ``next`` link (also provided in the ``link`` response header) to page through large
        result sets.

        **Required scope:** ``Apps.Read`` (Read-only access to applications)

        Args:
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``createdBy.email``, ``createdBy.name``, ``createdBy.userId``, ``description``,
                ``id``, ``instanceName``, ``licenses[name]``, ``logoUrl``, ``mainCategory.id``, ``mainCategory.name``,
                ``name``, ``otherCategories[id]``, ``otherCategories[name]``, ``riskLevel``, ``signOnUrl``, ``status``,
                ``vendor.id``, ``vendor.name`` - **date:** ``createdDtm``, ``lastModifiedDtm``,
                ``licenses[lastModifiedDtm]``, ``licenses[renewalDate]``, ``licenses[startDate]``,
                ``licenses[terminatedDate]`` - **boolean:** ``deleted`` - **custom fields:** ``customFields.<name>``
                **Filter examples** - ``name eq "Zoom"`` — The application named Zoom - ``name sw "Bam"`` — Applications
                whose name starts with "Bam", e.g. BambooHR - ``vendor.name eq "Microsoft"`` — Applications whose vendor
                is Microsoft - ``licenses[renewalDate ge "2022-01-01"]`` — Applications with a license that renews on or
                after 1 Jan 2022 - ``not (licenses[name] pr)`` — Applications with no license plans - ``lastModifiedDtm
                ge "2021-06-01"`` — Applications modified on or after 1 Jun 2021 - ``deleted eq true`` — Show deleted
                applications (excluded by default)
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
            await self._with_raw_response.get_api_apps_v1(
                filter_=filter_,
                q=q,
                since=since,
                until=until,
                after=after,
                limit=limit,
                request_options=request_options,
            ),
        )

    async def get_api_apps_v1_by_app_id(
        self, app_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> App:
        """Fetches a single application (a managed SaaS app in your organization) by its ID.

        **Required scope:** ``Apps.Read`` (Read-only access to applications)

        Args:
            app_id: The application's SaaS Manager ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi |
                RawError``."""
        return unwrap(await self._with_raw_response.get_api_apps_v1_by_app_id(app_id, request_options=request_options))

    async def get_api_apps_v1_by_app_id_users(
        self,
        app_id: str,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CustomerAppUserPage:
        """Returns a paginated list of the accounts (users) on a given application. Follow the ``next`` link to page
        through large result sets.

        **Required scope:** ``Apps.Users.Read`` (Read-only access to application accounts)

        Args:
            app_id: Value sent with the request.
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``email``, ``id``, ``name``, ``status`` - **date:** ``lastLoginDtm``,
                ``lastModifiedDtm`` - **boolean:** ``deleted`` **Filter examples** - ``status eq "Active"`` — Accounts
                that are currently active - ``email co "@example.com"`` — Accounts with an example.com email address -
                ``lastLoginDtm ge "2024-01-01"`` — Accounts that logged in on or after 1 Jan 2024 - ``not (lastLoginDtm
                pr)`` — Accounts that have never logged in - ``deleted eq true`` — Show deleted accounts (excluded by
                default)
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
            await self._with_raw_response.get_api_apps_v1_by_app_id_users(
                app_id,
                filter_=filter_,
                q=q,
                since=since,
                until=until,
                after=after,
                limit=limit,
                request_options=request_options,
            ),
        )

    async def get_api_apps_v1_categories(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> HierarchicalTag:
        """Returns the application category tags as a nested hierarchy.

        **Required scope:** ``Apps.Read`` (Read-only access to applications)

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Unauthorized Forbidden ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_api_apps_v1_categories(request_options=request_options))

    async def get_api_apps_v1_customfields(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CustomerAppFieldPage:
        """Returns the application custom fields defined for your organization. Use the field ``lookupKey`` values as
        the keys of the ``customFields`` object when creating or updating an application.

        **Required scope:** ``Apps.Read`` (Read-only access to applications)

        Args:
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource.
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
            ApiError: Unauthorized Forbidden ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_api_apps_v1_customfields(
                filter_=filter_,
                q=q,
                since=since,
                until=until,
                after=after,
                limit=limit,
                request_options=request_options,
            ),
        )

    async def patch_api_apps_v1_by_id(
        self, id_: str, body: AppPatch | AppPatchDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> App:
        """Partially updates an application: only the fields present in the request body are changed. Omitting a field
        leaves it untouched, whereas sending an explicit ``null`` clears it. At least one field must be supplied.

        **Required scope:** ``Apps.Write`` (Write access to applications)

        Args:
            id_: The application's SaaS Manager ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi |
                RawError``."""
        return unwrap(await self._with_raw_response.patch_api_apps_v1_by_id(id_, body, request_options=request_options))

    async def post_api_apps_v1(
        self, body: AppPost | AppPostDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> App:
        """Adds a managed application to your organization. Identify the underlying app with either ``globalAppId`` or
        ``globalAppName`` (exactly one is required). When supplying a name that does not match an app in the global
        catalog, supply ``vendorName`` and a new local vendor is created. Returns 409 if the application already exists.

        **Required scope:** ``Apps.Write`` (Write access to applications)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created

        Raises:
            ApiError: Bad Request Conflict Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi |
                RawError``."""
        return unwrap(await self._with_raw_response.post_api_apps_v1(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncApplicationsWithRawResponse:
        return self._with_raw_response


class ApplicationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_api_apps_v1(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomerAppPage, GetApiAppsV1ErrorBody]:
        """Returns a paginated list of the applications in your organization. Use ``filter`` and ``q`` to narrow the
        results, and follow the ``next`` link (also provided in the ``link`` response header) to page through large
        result sets.

        **Required scope:** ``Apps.Read`` (Read-only access to applications)

        Args:
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``createdBy.email``, ``createdBy.name``, ``createdBy.userId``, ``description``,
                ``id``, ``instanceName``, ``licenses[name]``, ``logoUrl``, ``mainCategory.id``, ``mainCategory.name``,
                ``name``, ``otherCategories[id]``, ``otherCategories[name]``, ``riskLevel``, ``signOnUrl``, ``status``,
                ``vendor.id``, ``vendor.name`` - **date:** ``createdDtm``, ``lastModifiedDtm``,
                ``licenses[lastModifiedDtm]``, ``licenses[renewalDate]``, ``licenses[startDate]``,
                ``licenses[terminatedDate]`` - **boolean:** ``deleted`` - **custom fields:** ``customFields.<name>``
                **Filter examples** - ``name eq "Zoom"`` — The application named Zoom - ``name sw "Bam"`` — Applications
                whose name starts with "Bam", e.g. BambooHR - ``vendor.name eq "Microsoft"`` — Applications whose vendor
                is Microsoft - ``licenses[renewalDate ge "2022-01-01"]`` — Applications with a license that renews on or
                after 1 Jan 2022 - ``not (licenses[name] pr)`` — Applications with no license plans - ``lastModifiedDtm
                ge "2021-06-01"`` — Applications modified on or after 1 Jun 2021 - ``deleted eq true`` — Show deleted
                applications (excluded by default)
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
            url_template=self._server.default_saa_s_manager_applications_api("/api/apps/v1"),
            query_params=[
                param[str | None]("filter", filter_),
                param[str | None]("q", q),
                param[RFC3339DateTime | None]("since", since),
                param[RFC3339DateTime | None]("until", until),
                param[str | None]("after", after),
                param[int | None]("limit", limit),
            ],
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Apps.Read")
            ),
            decoder=json_decoder[CustomerAppPage],
            error_mapper=get_api_apps_v1_error_mapper,
            request_options=request_options,
        )

    def get_api_apps_v1_by_app_id(
        self, app_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[App, GetApiAppsV1ByAppIdErrorBody]:
        """Fetches a single application (a managed SaaS app in your organization) by its ID.

        **Required scope:** ``Apps.Read`` (Read-only access to applications)

        Args:
            app_id: The application's SaaS Manager ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/apps/v1/{appId}"),
            path_params=[param[str]("appId", app_id)],
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Apps.Read")
            ),
            decoder=json_decoder[App],
            error_mapper=get_api_apps_v1_by_app_id_error_mapper,
            request_options=request_options,
        )

    def get_api_apps_v1_by_app_id_users(
        self,
        app_id: str,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomerAppUserPage, GetApiAppsV1ByAppIdUsersErrorBody]:
        """Returns a paginated list of the accounts (users) on a given application. Follow the ``next`` link to page
        through large result sets.

        **Required scope:** ``Apps.Users.Read`` (Read-only access to application accounts)

        Args:
            app_id: Value sent with the request.
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``email``, ``id``, ``name``, ``status`` - **date:** ``lastLoginDtm``,
                ``lastModifiedDtm`` - **boolean:** ``deleted`` **Filter examples** - ``status eq "Active"`` — Accounts
                that are currently active - ``email co "@example.com"`` — Accounts with an example.com email address -
                ``lastLoginDtm ge "2024-01-01"`` — Accounts that logged in on or after 1 Jan 2024 - ``not (lastLoginDtm
                pr)`` — Accounts that have never logged in - ``deleted eq true`` — Show deleted accounts (excluded by
                default)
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
            url_template=self._server.default_saa_s_manager_applications_api("/api/apps/v1/{appId}/users"),
            path_params=[param[str]("appId", app_id)],
            query_params=[
                param[str | None]("filter", filter_),
                param[str | None]("q", q),
                param[RFC3339DateTime | None]("since", since),
                param[RFC3339DateTime | None]("until", until),
                param[str | None]("after", after),
                param[int | None]("limit", limit),
            ],
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code,
                for_scopes(self._auth.oauth2_client_credentials, "Apps.Users.Read"),
            ),
            decoder=json_decoder[CustomerAppUserPage],
            error_mapper=get_api_apps_v1_by_app_id_users_error_mapper,
            request_options=request_options,
        )

    def get_api_apps_v1_categories(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[HierarchicalTag, GetApiAppsV1CategoriesErrorBody]:
        """Returns the application category tags as a nested hierarchy.

        **Required scope:** ``Apps.Read`` (Read-only access to applications)

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/apps/v1/categories"),
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Apps.Read")
            ),
            decoder=json_decoder[HierarchicalTag],
            error_mapper=get_api_apps_v1_categories_error_mapper,
            request_options=request_options,
        )

    def get_api_apps_v1_customfields(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomerAppFieldPage, GetApiAppsV1CustomfieldsErrorBody]:
        """Returns the application custom fields defined for your organization. Use the field ``lookupKey`` values as
        the keys of the ``customFields`` object when creating or updating an application.

        **Required scope:** ``Apps.Read`` (Read-only access to applications)

        Args:
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource.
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
            url_template=self._server.default_saa_s_manager_applications_api("/api/apps/v1/customfields"),
            query_params=[
                param[str | None]("filter", filter_),
                param[str | None]("q", q),
                param[RFC3339DateTime | None]("since", since),
                param[RFC3339DateTime | None]("until", until),
                param[str | None]("after", after),
                param[int | None]("limit", limit),
            ],
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Apps.Read")
            ),
            decoder=json_decoder[CustomerAppFieldPage],
            error_mapper=get_api_apps_v1_customfields_error_mapper,
            request_options=request_options,
        )

    def patch_api_apps_v1_by_id(
        self, id_: str, body: AppPatch | AppPatchDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[App, PatchApiAppsV1ByIdErrorBody]:
        """Partially updates an application: only the fields present in the request body are changed. Omitting a field
        leaves it untouched, whereas sending an explicit ``null`` clears it. At least one field must be supplied.

        **Required scope:** ``Apps.Write`` (Write access to applications)

        Args:
            id_: The application's SaaS Manager ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_saa_s_manager_applications_api("/api/apps/v1/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppPatch | AppPatchDict](body),
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Apps.Write")
            ),
            decoder=json_decoder[App],
            error_mapper=patch_api_apps_v1_by_id_error_mapper,
            request_options=request_options,
        )

    def post_api_apps_v1(
        self, body: AppPost | AppPostDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[App, PostApiAppsV1ErrorBody]:
        """Adds a managed application to your organization. Identify the underlying app with either ``globalAppId`` or
        ``globalAppName`` (exactly one is required). When supplying a name that does not match an app in the global
        catalog, supply ``vendorName`` and a new local vendor is created. Returns 409 if the application already exists.

        **Required scope:** ``Apps.Write`` (Write access to applications)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_saa_s_manager_applications_api("/api/apps/v1"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppPost | AppPostDict](body),
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Apps.Write")
            ),
            decoder=json_decoder[App],
            error_mapper=post_api_apps_v1_error_mapper,
            request_options=request_options,
        )


class AsyncApplicationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_api_apps_v1(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomerAppPage, GetApiAppsV1ErrorBody]:
        """Returns a paginated list of the applications in your organization. Use ``filter`` and ``q`` to narrow the
        results, and follow the ``next`` link (also provided in the ``link`` response header) to page through large
        result sets.

        **Required scope:** ``Apps.Read`` (Read-only access to applications)

        Args:
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``createdBy.email``, ``createdBy.name``, ``createdBy.userId``, ``description``,
                ``id``, ``instanceName``, ``licenses[name]``, ``logoUrl``, ``mainCategory.id``, ``mainCategory.name``,
                ``name``, ``otherCategories[id]``, ``otherCategories[name]``, ``riskLevel``, ``signOnUrl``, ``status``,
                ``vendor.id``, ``vendor.name`` - **date:** ``createdDtm``, ``lastModifiedDtm``,
                ``licenses[lastModifiedDtm]``, ``licenses[renewalDate]``, ``licenses[startDate]``,
                ``licenses[terminatedDate]`` - **boolean:** ``deleted`` - **custom fields:** ``customFields.<name>``
                **Filter examples** - ``name eq "Zoom"`` — The application named Zoom - ``name sw "Bam"`` — Applications
                whose name starts with "Bam", e.g. BambooHR - ``vendor.name eq "Microsoft"`` — Applications whose vendor
                is Microsoft - ``licenses[renewalDate ge "2022-01-01"]`` — Applications with a license that renews on or
                after 1 Jan 2022 - ``not (licenses[name] pr)`` — Applications with no license plans - ``lastModifiedDtm
                ge "2021-06-01"`` — Applications modified on or after 1 Jun 2021 - ``deleted eq true`` — Show deleted
                applications (excluded by default)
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
            url_template=self._server.default_saa_s_manager_applications_api("/api/apps/v1"),
            query_params=[
                param[str | None]("filter", filter_),
                param[str | None]("q", q),
                param[RFC3339DateTime | None]("since", since),
                param[RFC3339DateTime | None]("until", until),
                param[str | None]("after", after),
                param[int | None]("limit", limit),
            ],
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Apps.Read")
            ),
            decoder=async_json_decoder[CustomerAppPage],
            error_mapper=get_api_apps_v1_error_mapper,
            request_options=request_options,
        )

    async def get_api_apps_v1_by_app_id(
        self, app_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[App, GetApiAppsV1ByAppIdErrorBody]:
        """Fetches a single application (a managed SaaS app in your organization) by its ID.

        **Required scope:** ``Apps.Read`` (Read-only access to applications)

        Args:
            app_id: The application's SaaS Manager ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/apps/v1/{appId}"),
            path_params=[param[str]("appId", app_id)],
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Apps.Read")
            ),
            decoder=async_json_decoder[App],
            error_mapper=get_api_apps_v1_by_app_id_error_mapper,
            request_options=request_options,
        )

    async def get_api_apps_v1_by_app_id_users(
        self,
        app_id: str,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomerAppUserPage, GetApiAppsV1ByAppIdUsersErrorBody]:
        """Returns a paginated list of the accounts (users) on a given application. Follow the ``next`` link to page
        through large result sets.

        **Required scope:** ``Apps.Users.Read`` (Read-only access to application accounts)

        Args:
            app_id: Value sent with the request.
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``email``, ``id``, ``name``, ``status`` - **date:** ``lastLoginDtm``,
                ``lastModifiedDtm`` - **boolean:** ``deleted`` **Filter examples** - ``status eq "Active"`` — Accounts
                that are currently active - ``email co "@example.com"`` — Accounts with an example.com email address -
                ``lastLoginDtm ge "2024-01-01"`` — Accounts that logged in on or after 1 Jan 2024 - ``not (lastLoginDtm
                pr)`` — Accounts that have never logged in - ``deleted eq true`` — Show deleted accounts (excluded by
                default)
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
            url_template=self._server.default_saa_s_manager_applications_api("/api/apps/v1/{appId}/users"),
            path_params=[param[str]("appId", app_id)],
            query_params=[
                param[str | None]("filter", filter_),
                param[str | None]("q", q),
                param[RFC3339DateTime | None]("since", since),
                param[RFC3339DateTime | None]("until", until),
                param[str | None]("after", after),
                param[int | None]("limit", limit),
            ],
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code,
                for_scopes(self._auth.oauth2_client_credentials, "Apps.Users.Read"),
            ),
            decoder=async_json_decoder[CustomerAppUserPage],
            error_mapper=get_api_apps_v1_by_app_id_users_error_mapper,
            request_options=request_options,
        )

    async def get_api_apps_v1_categories(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[HierarchicalTag, GetApiAppsV1CategoriesErrorBody]:
        """Returns the application category tags as a nested hierarchy.

        **Required scope:** ``Apps.Read`` (Read-only access to applications)

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/apps/v1/categories"),
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Apps.Read")
            ),
            decoder=async_json_decoder[HierarchicalTag],
            error_mapper=get_api_apps_v1_categories_error_mapper,
            request_options=request_options,
        )

    async def get_api_apps_v1_customfields(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CustomerAppFieldPage, GetApiAppsV1CustomfieldsErrorBody]:
        """Returns the application custom fields defined for your organization. Use the field ``lookupKey`` values as
        the keys of the ``customFields`` object when creating or updating an application.

        **Required scope:** ``Apps.Read`` (Read-only access to applications)

        Args:
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource.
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
            url_template=self._server.default_saa_s_manager_applications_api("/api/apps/v1/customfields"),
            query_params=[
                param[str | None]("filter", filter_),
                param[str | None]("q", q),
                param[RFC3339DateTime | None]("since", since),
                param[RFC3339DateTime | None]("until", until),
                param[str | None]("after", after),
                param[int | None]("limit", limit),
            ],
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Apps.Read")
            ),
            decoder=async_json_decoder[CustomerAppFieldPage],
            error_mapper=get_api_apps_v1_customfields_error_mapper,
            request_options=request_options,
        )

    async def patch_api_apps_v1_by_id(
        self, id_: str, body: AppPatch | AppPatchDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[App, PatchApiAppsV1ByIdErrorBody]:
        """Partially updates an application: only the fields present in the request body are changed. Omitting a field
        leaves it untouched, whereas sending an explicit ``null`` clears it. At least one field must be supplied.

        **Required scope:** ``Apps.Write`` (Write access to applications)

        Args:
            id_: The application's SaaS Manager ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_saa_s_manager_applications_api("/api/apps/v1/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppPatch | AppPatchDict](body),
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Apps.Write")
            ),
            decoder=async_json_decoder[App],
            error_mapper=patch_api_apps_v1_by_id_error_mapper,
            request_options=request_options,
        )

    async def post_api_apps_v1(
        self, body: AppPost | AppPostDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[App, PostApiAppsV1ErrorBody]:
        """Adds a managed application to your organization. Identify the underlying app with either ``globalAppId`` or
        ``globalAppName`` (exactly one is required). When supplying a name that does not match an app in the global
        catalog, supply ``vendorName`` and a new local vendor is created. Returns 409 if the application already exists.

        **Required scope:** ``Apps.Write`` (Write access to applications)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_saa_s_manager_applications_api("/api/apps/v1"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[AppPost | AppPostDict](body),
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Apps.Write")
            ),
            decoder=async_json_decoder[App],
            error_mapper=post_api_apps_v1_error_mapper,
            request_options=request_options,
        )
