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
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    empty_response,
    for_scopes,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_api_people_v1_teams_by_id_error import (
    DeleteApiPeopleV1TeamsByIdErrorBody,
    delete_api_people_v1_teams_by_id_error_mapper,
)
from ..errors.get_api_people_v1_teams_by_id_error import (
    GetApiPeopleV1TeamsByIdErrorBody,
    get_api_people_v1_teams_by_id_error_mapper,
)
from ..errors.get_api_people_v1_teams_list_error import (
    GetApiPeopleV1TeamsListErrorBody,
    get_api_people_v1_teams_list_error_mapper,
)
from ..errors.get_api_people_v1_teams_tree_error import (
    GetApiPeopleV1TeamsTreeErrorBody,
    get_api_people_v1_teams_tree_error_mapper,
)
from ..errors.put_api_people_v1_teams_error import PutApiPeopleV1TeamsErrorBody, put_api_people_v1_teams_error_mapper
from ..models.team_list_item import TeamListItem, TeamListItemDict
from ..models.team_tree import TeamTree
from ..server.server import Server


class Teams:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TeamsWithRawResponse(client, server, auth)

    def delete_api_people_v1_teams_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the team with the given ID, along with its descendants, and removes the corresponding memberships
        from people. Teams that are in use by integrations cannot be deleted.

        **Required scope:** ``People.Write`` (Write access to people and teams)

        Args:
            id_: The team's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi |
                RawError``."""
        return unwrap(self._with_raw_response.delete_api_people_v1_teams_by_id(id_, request_options=request_options))

    def get_api_people_v1_teams_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> TeamListItem:
        """Fetches a single team by ID, including its parent team ID (if any).

        **Required scope:** ``People.Read`` (Read-only access to people and teams)

        Args:
            id_: The team's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi |
                RawError``."""
        return unwrap(self._with_raw_response.get_api_people_v1_teams_by_id(id_, request_options=request_options))

    def get_api_people_v1_teams_list(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[TeamListItem]:
        """Returns all teams as a flat list; each entry carries its parent team ID (if any).

        **Required scope:** ``People.Read`` (Read-only access to people and teams)

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Unauthorized Forbidden ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_api_people_v1_teams_list(request_options=request_options))

    def get_api_people_v1_teams_tree(self, *, request_options: RequestOptionsOrDict | None = None) -> list[TeamTree]:
        """Returns all teams as a nested tree, starting from the root teams.

        **Required scope:** ``People.Read`` (Read-only access to people and teams)

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Unauthorized Forbidden ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_api_people_v1_teams_tree(request_options=request_options))

    def put_api_people_v1_teams(
        self,
        *,
        body: TeamListItem | TeamListItemDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TeamListItem:
        """Creates a new team when no ID is supplied (returns 201 with the created team), or updates an existing team's
        name and/or parent when an ID is supplied (returns 200). A team cannot be moved beneath one of its own
        descendants.

        **Required scope:** ``People.Write`` (Write access to people and teams)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created

        Raises:
            ApiError: Bad Request Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi |
                RawError``."""
        return unwrap(self._with_raw_response.put_api_people_v1_teams(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> TeamsWithRawResponse:
        return self._with_raw_response


class AsyncTeams:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTeamsWithRawResponse(client, server, auth)

    async def delete_api_people_v1_teams_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the team with the given ID, along with its descendants, and removes the corresponding memberships
        from people. Teams that are in use by integrations cannot be deleted.

        **Required scope:** ``People.Write`` (Write access to people and teams)

        Args:
            id_: The team's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_api_people_v1_teams_by_id(id_, request_options=request_options)
        )

    async def get_api_people_v1_teams_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> TeamListItem:
        """Fetches a single team by ID, including its parent team ID (if any).

        **Required scope:** ``People.Read`` (Read-only access to people and teams)

        Args:
            id_: The team's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi |
                RawError``."""
        return unwrap(await self._with_raw_response.get_api_people_v1_teams_by_id(id_, request_options=request_options))

    async def get_api_people_v1_teams_list(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[TeamListItem]:
        """Returns all teams as a flat list; each entry carries its parent team ID (if any).

        **Required scope:** ``People.Read`` (Read-only access to people and teams)

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Unauthorized Forbidden ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_api_people_v1_teams_list(request_options=request_options))

    async def get_api_people_v1_teams_tree(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[TeamTree]:
        """Returns all teams as a nested tree, starting from the root teams.

        **Required scope:** ``People.Read`` (Read-only access to people and teams)

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Unauthorized Forbidden ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_api_people_v1_teams_tree(request_options=request_options))

    async def put_api_people_v1_teams(
        self,
        *,
        body: TeamListItem | TeamListItemDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TeamListItem:
        """Creates a new team when no ID is supplied (returns 201 with the created team), or updates an existing team's
        name and/or parent when an ID is supplied (returns 200). A team cannot be moved beneath one of its own
        descendants.

        **Required scope:** ``People.Write`` (Write access to people and teams)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created

        Raises:
            ApiError: Bad Request Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi |
                RawError``."""
        return unwrap(await self._with_raw_response.put_api_people_v1_teams(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncTeamsWithRawResponse:
        return self._with_raw_response


class TeamsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_api_people_v1_teams_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteApiPeopleV1TeamsByIdErrorBody]:
        """Deletes the team with the given ID, along with its descendants, and removes the corresponding memberships
        from people. Teams that are in use by integrations cannot be deleted.

        **Required scope:** ``People.Write`` (Write access to people and teams)

        Args:
            id_: The team's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_saa_s_manager_applications_api("/api/people/v1/teams/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "People.Write")
            ),
            decoder=empty_response,
            error_mapper=delete_api_people_v1_teams_by_id_error_mapper,
            request_options=request_options,
        )

    def get_api_people_v1_teams_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[TeamListItem, GetApiPeopleV1TeamsByIdErrorBody]:
        """Fetches a single team by ID, including its parent team ID (if any).

        **Required scope:** ``People.Read`` (Read-only access to people and teams)

        Args:
            id_: The team's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/people/v1/teams/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "People.Read")
            ),
            decoder=json_decoder[TeamListItem],
            error_mapper=get_api_people_v1_teams_by_id_error_mapper,
            request_options=request_options,
        )

    def get_api_people_v1_teams_list(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[TeamListItem], GetApiPeopleV1TeamsListErrorBody]:
        """Returns all teams as a flat list; each entry carries its parent team ID (if any).

        **Required scope:** ``People.Read`` (Read-only access to people and teams)

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/people/v1/teams/list"),
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "People.Read")
            ),
            decoder=json_decoder[list[TeamListItem]],
            error_mapper=get_api_people_v1_teams_list_error_mapper,
            request_options=request_options,
        )

    def get_api_people_v1_teams_tree(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[TeamTree], GetApiPeopleV1TeamsTreeErrorBody]:
        """Returns all teams as a nested tree, starting from the root teams.

        **Required scope:** ``People.Read`` (Read-only access to people and teams)

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/people/v1/teams/tree"),
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "People.Read")
            ),
            decoder=json_decoder[list[TeamTree]],
            error_mapper=get_api_people_v1_teams_tree_error_mapper,
            request_options=request_options,
        )

    def put_api_people_v1_teams(
        self,
        *,
        body: TeamListItem | TeamListItemDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TeamListItem, PutApiPeopleV1TeamsErrorBody]:
        """Creates a new team when no ID is supplied (returns 201 with the created team), or updates an existing team's
        name and/or parent when an ID is supplied (returns 200). A team cannot be moved beneath one of its own
        descendants.

        **Required scope:** ``People.Write`` (Write access to people and teams)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_saa_s_manager_applications_api("/api/people/v1/teams"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TeamListItem | TeamListItemDict | None](body),
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "People.Write")
            ),
            decoder=json_decoder[TeamListItem],
            error_mapper=put_api_people_v1_teams_error_mapper,
            request_options=request_options,
        )


class AsyncTeamsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_api_people_v1_teams_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteApiPeopleV1TeamsByIdErrorBody]:
        """Deletes the team with the given ID, along with its descendants, and removes the corresponding memberships
        from people. Teams that are in use by integrations cannot be deleted.

        **Required scope:** ``People.Write`` (Write access to people and teams)

        Args:
            id_: The team's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_saa_s_manager_applications_api("/api/people/v1/teams/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "People.Write")
            ),
            decoder=async_empty_response,
            error_mapper=delete_api_people_v1_teams_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_api_people_v1_teams_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[TeamListItem, GetApiPeopleV1TeamsByIdErrorBody]:
        """Fetches a single team by ID, including its parent team ID (if any).

        **Required scope:** ``People.Read`` (Read-only access to people and teams)

        Args:
            id_: The team's ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/people/v1/teams/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "People.Read")
            ),
            decoder=async_json_decoder[TeamListItem],
            error_mapper=get_api_people_v1_teams_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_api_people_v1_teams_list(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[TeamListItem], GetApiPeopleV1TeamsListErrorBody]:
        """Returns all teams as a flat list; each entry carries its parent team ID (if any).

        **Required scope:** ``People.Read`` (Read-only access to people and teams)

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/people/v1/teams/list"),
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "People.Read")
            ),
            decoder=async_json_decoder[list[TeamListItem]],
            error_mapper=get_api_people_v1_teams_list_error_mapper,
            request_options=request_options,
        )

    async def get_api_people_v1_teams_tree(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[TeamTree], GetApiPeopleV1TeamsTreeErrorBody]:
        """Returns all teams as a nested tree, starting from the root teams.

        **Required scope:** ``People.Read`` (Read-only access to people and teams)

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/people/v1/teams/tree"),
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "People.Read")
            ),
            decoder=async_json_decoder[list[TeamTree]],
            error_mapper=get_api_people_v1_teams_tree_error_mapper,
            request_options=request_options,
        )

    async def put_api_people_v1_teams(
        self,
        *,
        body: TeamListItem | TeamListItemDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TeamListItem, PutApiPeopleV1TeamsErrorBody]:
        """Creates a new team when no ID is supplied (returns 201 with the created team), or updates an existing team's
        name and/or parent when an ID is supplied (returns 200). A team cannot be moved beneath one of its own
        descendants.

        **Required scope:** ``People.Write`` (Write access to people and teams)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_saa_s_manager_applications_api("/api/people/v1/teams"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TeamListItem | TeamListItemDict | None](body),
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "People.Write")
            ),
            decoder=async_json_decoder[TeamListItem],
            error_mapper=put_api_people_v1_teams_error_mapper,
            request_options=request_options,
        )
