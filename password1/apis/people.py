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
from ..errors.get_api_people_v1_by_id_apps_error import (
    GetApiPeopleV1ByIdAppsErrorBody,
    get_api_people_v1_by_id_apps_error_mapper,
)
from ..errors.get_api_people_v1_by_id_error import GetApiPeopleV1ByIdErrorBody, get_api_people_v1_by_id_error_mapper
from ..errors.get_api_people_v1_error import GetApiPeopleV1ErrorBody, get_api_people_v1_error_mapper
from ..errors.patch_api_people_v1_by_id_error import (
    PatchApiPeopleV1ByIdErrorBody,
    patch_api_people_v1_by_id_error_mapper,
)
from ..errors.put_api_people_v1_by_id_error import PutApiPeopleV1ByIdErrorBody, put_api_people_v1_by_id_error_mapper
from ..models.person import Person
from ..models.person_app_page import PersonAppPage
from ..models.person_page import PersonPage
from ..models.person_patch import PersonPatch, PersonPatchDict
from ..models.person_put import PersonPut, PersonPutDict
from ..server.server import Server


class People:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = PeopleWithRawResponse(client, server, auth)

    def get_api_people_v1(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PersonPage:
        """Returns a paginated list of the people in your organization. Use ``filter`` and ``q`` to narrow the results,
        and follow the ``next`` link (also provided in the ``link`` response header) to page through large result sets.

        **Required scope:** ``People.Read`` (Read-only access to people and teams)

        Args:
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``aliases``, ``costCenter``, ``costCenterId``, ``createdBy.email``,
                ``createdBy.name``, ``createdBy.userId``, ``email``, ``employeeId``, ``firstName``, ``id``,
                ``jobTitle``, ``lastModifiedBy.email``, ``lastModifiedBy.name``, ``lastModifiedBy.userId``,
                ``lastName``, ``location``, ``locationCountryCode``, ``locationId``, ``locationTimezone``,
                ``loginName``, ``organizationalUnit``, ``personType``, ``personalAddress.city``,
                ``personalAddress.countryCode``, ``personalAddress.stateOrProvince``,
                ``personalAddress.streetAddress1``, ``personalAddress.streetAddress2``,
                ``personalAddress.zipOrPostalCode``, ``phoneNumber``, ``status``, ``teams[id]``, ``teams[name]``,
                ``timezone`` - **date:** ``createdDtm``, ``lastModifiedDtm``, ``leavingDate``, ``startDate`` - **custom
                fields:** ``customFields.<name>`` **Filter examples** - ``email eq "john.doe@example.com"`` — The person
                with this email address - ``firstName sw "Jan"`` — People whose first name starts with "Jan" -
                ``teams[name eq "Developers"]`` — People in the Developers team - ``not (leavingDate pr)`` — People with
                no leaving date - ``status eq "Active" and lastModifiedDtm ge "2024-01-01"`` — Active people modified on
                or after 1 Jan 2024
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
            self._with_raw_response.get_api_people_v1(
                filter_=filter_,
                q=q,
                since=since,
                until=until,
                after=after,
                limit=limit,
                request_options=request_options,
            ),
        )

    def get_api_people_v1_by_id(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Person:
        """Fetches a single person by their SaaS Manager ID (a UUID) or by email address. If an email address matches
        more than one person a 409 Conflict is returned.

        **Required scope:** ``People.Read`` (Read-only access to people and teams)

        Args:
            id_: The person's SaaS Manager ID (UUID) or an email address.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Not Found Conflict Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi |
                RawError``."""
        return unwrap(self._with_raw_response.get_api_people_v1_by_id(id_, request_options=request_options))

    def get_api_people_v1_by_id_apps(
        self,
        id_: str,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> PersonAppPage:
        """Returns a paginated list of the applications a person has an account on, identified by their SaaS Manager ID
        or email address. If an email address matches more than one person a 409 Conflict is returned.

        **Required scope:** ``People.Read`` (Read-only access to people and teams)

        Args:
            id_: The person's SaaS Manager ID (UUID) or an email address.
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``appUser.email``, ``appUser.id``, ``appUser.name``, ``appUser.status``,
                ``app[status]``, ``id``, ``name``, ``status`` - **date:** ``appUser.lastLoginDtm``,
                ``appUser.lastModifiedDtm`` - **boolean:** ``appUser.deleted`` **Filter examples** - ``name sw "Sales"``
                — Applications whose name starts with "Sales" - ``appUser.status eq "Active"`` — Applications where the
                person's account is active - ``appUser.lastLoginDtm ge "2024-01-01"`` — Applications the person logged
                in to on or after 1 Jan 2024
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
            ApiError: Bad Request Not Found Conflict Unauthorized Forbidden ``error`` is
                ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(
            self._with_raw_response.get_api_people_v1_by_id_apps(
                id_,
                filter_=filter_,
                q=q,
                since=since,
                until=until,
                after=after,
                limit=limit,
                request_options=request_options,
            ),
        )

    def patch_api_people_v1_by_id(
        self,
        id_: str,
        *,
        body: PersonPatch | PersonPatchDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Person:
        """Partially updates a person: only the fields present in the request body are changed. Omitting a field leaves
        it untouched, whereas sending an explicit ``null`` clears it. At least one field must be supplied.

        **Required scope:** ``People.Write`` (Write access to people and teams)

        Args:
            id_: The person's SaaS Manager ID (UUID) or an email address.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Not Found Conflict Unauthorized Forbidden ``error`` is
                ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(
            self._with_raw_response.patch_api_people_v1_by_id(id_, body=body, request_options=request_options)
        )

    def put_api_people_v1_by_id(
        self,
        id_: str,
        *,
        body: PersonPut | PersonPutDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> Person:
        """Creates a new person, or fully replaces an existing one when an ID is supplied (in the route or in the body).
        When creating, the email address must not already be in use. Set the line manager with lineManagerId or
        lineManagerEmail. Team membership is replaced wholesale: supply either teams (by ID or name) or teamIds (not
        both) — omitting both removes the person's manually-assigned teams.

        **Required scope:** ``People.Write`` (Write access to people and teams)

        Args:
            id_: Optional SaaS Manager person ID (UUID) to replace. If omitted a new person is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Not Found Conflict Unauthorized Forbidden ``error`` is
                ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(self._with_raw_response.put_api_people_v1_by_id(id_, body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> PeopleWithRawResponse:
        return self._with_raw_response


class AsyncPeople:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncPeopleWithRawResponse(client, server, auth)

    async def get_api_people_v1(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PersonPage:
        """Returns a paginated list of the people in your organization. Use ``filter`` and ``q`` to narrow the results,
        and follow the ``next`` link (also provided in the ``link`` response header) to page through large result sets.

        **Required scope:** ``People.Read`` (Read-only access to people and teams)

        Args:
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``aliases``, ``costCenter``, ``costCenterId``, ``createdBy.email``,
                ``createdBy.name``, ``createdBy.userId``, ``email``, ``employeeId``, ``firstName``, ``id``,
                ``jobTitle``, ``lastModifiedBy.email``, ``lastModifiedBy.name``, ``lastModifiedBy.userId``,
                ``lastName``, ``location``, ``locationCountryCode``, ``locationId``, ``locationTimezone``,
                ``loginName``, ``organizationalUnit``, ``personType``, ``personalAddress.city``,
                ``personalAddress.countryCode``, ``personalAddress.stateOrProvince``,
                ``personalAddress.streetAddress1``, ``personalAddress.streetAddress2``,
                ``personalAddress.zipOrPostalCode``, ``phoneNumber``, ``status``, ``teams[id]``, ``teams[name]``,
                ``timezone`` - **date:** ``createdDtm``, ``lastModifiedDtm``, ``leavingDate``, ``startDate`` - **custom
                fields:** ``customFields.<name>`` **Filter examples** - ``email eq "john.doe@example.com"`` — The person
                with this email address - ``firstName sw "Jan"`` — People whose first name starts with "Jan" -
                ``teams[name eq "Developers"]`` — People in the Developers team - ``not (leavingDate pr)`` — People with
                no leaving date - ``status eq "Active" and lastModifiedDtm ge "2024-01-01"`` — Active people modified on
                or after 1 Jan 2024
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
            await self._with_raw_response.get_api_people_v1(
                filter_=filter_,
                q=q,
                since=since,
                until=until,
                after=after,
                limit=limit,
                request_options=request_options,
            ),
        )

    async def get_api_people_v1_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Person:
        """Fetches a single person by their SaaS Manager ID (a UUID) or by email address. If an email address matches
        more than one person a 409 Conflict is returned.

        **Required scope:** ``People.Read`` (Read-only access to people and teams)

        Args:
            id_: The person's SaaS Manager ID (UUID) or an email address.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Not Found Conflict Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi |
                RawError``."""
        return unwrap(await self._with_raw_response.get_api_people_v1_by_id(id_, request_options=request_options))

    async def get_api_people_v1_by_id_apps(
        self,
        id_: str,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> PersonAppPage:
        """Returns a paginated list of the applications a person has an account on, identified by their SaaS Manager ID
        or email address. If an email address matches more than one person a 409 Conflict is returned.

        **Required scope:** ``People.Read`` (Read-only access to people and teams)

        Args:
            id_: The person's SaaS Manager ID (UUID) or an email address.
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``appUser.email``, ``appUser.id``, ``appUser.name``, ``appUser.status``,
                ``app[status]``, ``id``, ``name``, ``status`` - **date:** ``appUser.lastLoginDtm``,
                ``appUser.lastModifiedDtm`` - **boolean:** ``appUser.deleted`` **Filter examples** - ``name sw "Sales"``
                — Applications whose name starts with "Sales" - ``appUser.status eq "Active"`` — Applications where the
                person's account is active - ``appUser.lastLoginDtm ge "2024-01-01"`` — Applications the person logged
                in to on or after 1 Jan 2024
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
            ApiError: Bad Request Not Found Conflict Unauthorized Forbidden ``error`` is
                ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(
            await self._with_raw_response.get_api_people_v1_by_id_apps(
                id_,
                filter_=filter_,
                q=q,
                since=since,
                until=until,
                after=after,
                limit=limit,
                request_options=request_options,
            ),
        )

    async def patch_api_people_v1_by_id(
        self,
        id_: str,
        *,
        body: PersonPatch | PersonPatchDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Person:
        """Partially updates a person: only the fields present in the request body are changed. Omitting a field leaves
        it untouched, whereas sending an explicit ``null`` clears it. At least one field must be supplied.

        **Required scope:** ``People.Write`` (Write access to people and teams)

        Args:
            id_: The person's SaaS Manager ID (UUID) or an email address.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Not Found Conflict Unauthorized Forbidden ``error`` is
                ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(
            await self._with_raw_response.patch_api_people_v1_by_id(id_, body=body, request_options=request_options)
        )

    async def put_api_people_v1_by_id(
        self,
        id_: str,
        *,
        body: PersonPut | PersonPutDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> Person:
        """Creates a new person, or fully replaces an existing one when an ID is supplied (in the route or in the body).
        When creating, the email address must not already be in use. Set the line manager with lineManagerId or
        lineManagerEmail. Team membership is replaced wholesale: supply either teams (by ID or name) or teamIds (not
        both) — omitting both removes the person's manually-assigned teams.

        **Required scope:** ``People.Write`` (Write access to people and teams)

        Args:
            id_: Optional SaaS Manager person ID (UUID) to replace. If omitted a new person is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Not Found Conflict Unauthorized Forbidden ``error`` is
                ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(
            await self._with_raw_response.put_api_people_v1_by_id(id_, body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncPeopleWithRawResponse:
        return self._with_raw_response


class PeopleWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_api_people_v1(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PersonPage, GetApiPeopleV1ErrorBody]:
        """Returns a paginated list of the people in your organization. Use ``filter`` and ``q`` to narrow the results,
        and follow the ``next`` link (also provided in the ``link`` response header) to page through large result sets.

        **Required scope:** ``People.Read`` (Read-only access to people and teams)

        Args:
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``aliases``, ``costCenter``, ``costCenterId``, ``createdBy.email``,
                ``createdBy.name``, ``createdBy.userId``, ``email``, ``employeeId``, ``firstName``, ``id``,
                ``jobTitle``, ``lastModifiedBy.email``, ``lastModifiedBy.name``, ``lastModifiedBy.userId``,
                ``lastName``, ``location``, ``locationCountryCode``, ``locationId``, ``locationTimezone``,
                ``loginName``, ``organizationalUnit``, ``personType``, ``personalAddress.city``,
                ``personalAddress.countryCode``, ``personalAddress.stateOrProvince``,
                ``personalAddress.streetAddress1``, ``personalAddress.streetAddress2``,
                ``personalAddress.zipOrPostalCode``, ``phoneNumber``, ``status``, ``teams[id]``, ``teams[name]``,
                ``timezone`` - **date:** ``createdDtm``, ``lastModifiedDtm``, ``leavingDate``, ``startDate`` - **custom
                fields:** ``customFields.<name>`` **Filter examples** - ``email eq "john.doe@example.com"`` — The person
                with this email address - ``firstName sw "Jan"`` — People whose first name starts with "Jan" -
                ``teams[name eq "Developers"]`` — People in the Developers team - ``not (leavingDate pr)`` — People with
                no leaving date - ``status eq "Active" and lastModifiedDtm ge "2024-01-01"`` — Active people modified on
                or after 1 Jan 2024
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
            url_template=self._server.default_saa_s_manager_applications_api("/api/people/v1"),
            query_params=[
                param[str | None]("filter", filter_),
                param[str | None]("q", q),
                param[RFC3339DateTime | None]("since", since),
                param[RFC3339DateTime | None]("until", until),
                param[str | None]("after", after),
                param[int | None]("limit", limit),
            ],
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "People.Read")
            ),
            decoder=json_decoder[PersonPage],
            error_mapper=get_api_people_v1_error_mapper,
            request_options=request_options,
        )

    def get_api_people_v1_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Person, GetApiPeopleV1ByIdErrorBody]:
        """Fetches a single person by their SaaS Manager ID (a UUID) or by email address. If an email address matches
        more than one person a 409 Conflict is returned.

        **Required scope:** ``People.Read`` (Read-only access to people and teams)

        Args:
            id_: The person's SaaS Manager ID (UUID) or an email address.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/people/v1/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "People.Read")
            ),
            decoder=json_decoder[Person],
            error_mapper=get_api_people_v1_by_id_error_mapper,
            request_options=request_options,
        )

    def get_api_people_v1_by_id_apps(
        self,
        id_: str,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[PersonAppPage, GetApiPeopleV1ByIdAppsErrorBody]:
        """Returns a paginated list of the applications a person has an account on, identified by their SaaS Manager ID
        or email address. If an email address matches more than one person a 409 Conflict is returned.

        **Required scope:** ``People.Read`` (Read-only access to people and teams)

        Args:
            id_: The person's SaaS Manager ID (UUID) or an email address.
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``appUser.email``, ``appUser.id``, ``appUser.name``, ``appUser.status``,
                ``app[status]``, ``id``, ``name``, ``status`` - **date:** ``appUser.lastLoginDtm``,
                ``appUser.lastModifiedDtm`` - **boolean:** ``appUser.deleted`` **Filter examples** - ``name sw "Sales"``
                — Applications whose name starts with "Sales" - ``appUser.status eq "Active"`` — Applications where the
                person's account is active - ``appUser.lastLoginDtm ge "2024-01-01"`` — Applications the person logged
                in to on or after 1 Jan 2024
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
            url_template=self._server.default_saa_s_manager_applications_api("/api/people/v1/{id}/apps"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[str | None]("filter", filter_),
                param[str | None]("q", q),
                param[RFC3339DateTime | None]("since", since),
                param[RFC3339DateTime | None]("until", until),
                param[str | None]("after", after),
                param[int | None]("limit", limit),
            ],
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "People.Read")
            ),
            decoder=json_decoder[PersonAppPage],
            error_mapper=get_api_people_v1_by_id_apps_error_mapper,
            request_options=request_options,
        )

    def patch_api_people_v1_by_id(
        self,
        id_: str,
        *,
        body: PersonPatch | PersonPatchDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Person, PatchApiPeopleV1ByIdErrorBody]:
        """Partially updates a person: only the fields present in the request body are changed. Omitting a field leaves
        it untouched, whereas sending an explicit ``null`` clears it. At least one field must be supplied.

        **Required scope:** ``People.Write`` (Write access to people and teams)

        Args:
            id_: The person's SaaS Manager ID (UUID) or an email address.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_saa_s_manager_applications_api("/api/people/v1/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PersonPatch | PersonPatchDict | None](body),
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "People.Write")
            ),
            decoder=json_decoder[Person],
            error_mapper=patch_api_people_v1_by_id_error_mapper,
            request_options=request_options,
        )

    def put_api_people_v1_by_id(
        self,
        id_: str,
        *,
        body: PersonPut | PersonPutDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[Person, PutApiPeopleV1ByIdErrorBody]:
        """Creates a new person, or fully replaces an existing one when an ID is supplied (in the route or in the body).
        When creating, the email address must not already be in use. Set the line manager with lineManagerId or
        lineManagerEmail. Team membership is replaced wholesale: supply either teams (by ID or name) or teamIds (not
        both) — omitting both removes the person's manually-assigned teams.

        **Required scope:** ``People.Write`` (Write access to people and teams)

        Args:
            id_: Optional SaaS Manager person ID (UUID) to replace. If omitted a new person is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_saa_s_manager_applications_api("/api/people/v1/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PersonPut | PersonPutDict | None](body),
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "People.Write")
            ),
            decoder=json_decoder[Person],
            error_mapper=put_api_people_v1_by_id_error_mapper,
            request_options=request_options,
        )


class AsyncPeopleWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_api_people_v1(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PersonPage, GetApiPeopleV1ErrorBody]:
        """Returns a paginated list of the people in your organization. Use ``filter`` and ``q`` to narrow the results,
        and follow the ``next`` link (also provided in the ``link`` response header) to page through large result sets.

        **Required scope:** ``People.Read`` (Read-only access to people and teams)

        Args:
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``aliases``, ``costCenter``, ``costCenterId``, ``createdBy.email``,
                ``createdBy.name``, ``createdBy.userId``, ``email``, ``employeeId``, ``firstName``, ``id``,
                ``jobTitle``, ``lastModifiedBy.email``, ``lastModifiedBy.name``, ``lastModifiedBy.userId``,
                ``lastName``, ``location``, ``locationCountryCode``, ``locationId``, ``locationTimezone``,
                ``loginName``, ``organizationalUnit``, ``personType``, ``personalAddress.city``,
                ``personalAddress.countryCode``, ``personalAddress.stateOrProvince``,
                ``personalAddress.streetAddress1``, ``personalAddress.streetAddress2``,
                ``personalAddress.zipOrPostalCode``, ``phoneNumber``, ``status``, ``teams[id]``, ``teams[name]``,
                ``timezone`` - **date:** ``createdDtm``, ``lastModifiedDtm``, ``leavingDate``, ``startDate`` - **custom
                fields:** ``customFields.<name>`` **Filter examples** - ``email eq "john.doe@example.com"`` — The person
                with this email address - ``firstName sw "Jan"`` — People whose first name starts with "Jan" -
                ``teams[name eq "Developers"]`` — People in the Developers team - ``not (leavingDate pr)`` — People with
                no leaving date - ``status eq "Active" and lastModifiedDtm ge "2024-01-01"`` — Active people modified on
                or after 1 Jan 2024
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
            url_template=self._server.default_saa_s_manager_applications_api("/api/people/v1"),
            query_params=[
                param[str | None]("filter", filter_),
                param[str | None]("q", q),
                param[RFC3339DateTime | None]("since", since),
                param[RFC3339DateTime | None]("until", until),
                param[str | None]("after", after),
                param[int | None]("limit", limit),
            ],
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "People.Read")
            ),
            decoder=async_json_decoder[PersonPage],
            error_mapper=get_api_people_v1_error_mapper,
            request_options=request_options,
        )

    async def get_api_people_v1_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Person, GetApiPeopleV1ByIdErrorBody]:
        """Fetches a single person by their SaaS Manager ID (a UUID) or by email address. If an email address matches
        more than one person a 409 Conflict is returned.

        **Required scope:** ``People.Read`` (Read-only access to people and teams)

        Args:
            id_: The person's SaaS Manager ID (UUID) or an email address.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/people/v1/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "People.Read")
            ),
            decoder=async_json_decoder[Person],
            error_mapper=get_api_people_v1_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_api_people_v1_by_id_apps(
        self,
        id_: str,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[PersonAppPage, GetApiPeopleV1ByIdAppsErrorBody]:
        """Returns a paginated list of the applications a person has an account on, identified by their SaaS Manager ID
        or email address. If an email address matches more than one person a 409 Conflict is returned.

        **Required scope:** ``People.Read`` (Read-only access to people and teams)

        Args:
            id_: The person's SaaS Manager ID (UUID) or an email address.
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``appUser.email``, ``appUser.id``, ``appUser.name``, ``appUser.status``,
                ``app[status]``, ``id``, ``name``, ``status`` - **date:** ``appUser.lastLoginDtm``,
                ``appUser.lastModifiedDtm`` - **boolean:** ``appUser.deleted`` **Filter examples** - ``name sw "Sales"``
                — Applications whose name starts with "Sales" - ``appUser.status eq "Active"`` — Applications where the
                person's account is active - ``appUser.lastLoginDtm ge "2024-01-01"`` — Applications the person logged
                in to on or after 1 Jan 2024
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
            url_template=self._server.default_saa_s_manager_applications_api("/api/people/v1/{id}/apps"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[str | None]("filter", filter_),
                param[str | None]("q", q),
                param[RFC3339DateTime | None]("since", since),
                param[RFC3339DateTime | None]("until", until),
                param[str | None]("after", after),
                param[int | None]("limit", limit),
            ],
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "People.Read")
            ),
            decoder=async_json_decoder[PersonAppPage],
            error_mapper=get_api_people_v1_by_id_apps_error_mapper,
            request_options=request_options,
        )

    async def patch_api_people_v1_by_id(
        self,
        id_: str,
        *,
        body: PersonPatch | PersonPatchDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Person, PatchApiPeopleV1ByIdErrorBody]:
        """Partially updates a person: only the fields present in the request body are changed. Omitting a field leaves
        it untouched, whereas sending an explicit ``null`` clears it. At least one field must be supplied.

        **Required scope:** ``People.Write`` (Write access to people and teams)

        Args:
            id_: The person's SaaS Manager ID (UUID) or an email address.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_saa_s_manager_applications_api("/api/people/v1/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PersonPatch | PersonPatchDict | None](body),
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "People.Write")
            ),
            decoder=async_json_decoder[Person],
            error_mapper=patch_api_people_v1_by_id_error_mapper,
            request_options=request_options,
        )

    async def put_api_people_v1_by_id(
        self,
        id_: str,
        *,
        body: PersonPut | PersonPutDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[Person, PutApiPeopleV1ByIdErrorBody]:
        """Creates a new person, or fully replaces an existing one when an ID is supplied (in the route or in the body).
        When creating, the email address must not already be in use. Set the line manager with lineManagerId or
        lineManagerEmail. Team membership is replaced wholesale: supply either teams (by ID or name) or teamIds (not
        both) — omitting both removes the person's manually-assigned teams.

        **Required scope:** ``People.Write`` (Write access to people and teams)

        Args:
            id_: Optional SaaS Manager person ID (UUID) to replace. If omitted a new person is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_saa_s_manager_applications_api("/api/people/v1/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[PersonPut | PersonPutDict | None](body),
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "People.Write")
            ),
            decoder=async_json_decoder[Person],
            error_mapper=put_api_people_v1_by_id_error_mapper,
            request_options=request_options,
        )
