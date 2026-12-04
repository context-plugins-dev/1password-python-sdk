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
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    empty_response,
    for_scopes,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.delete_api_scim_v2_users_by_user_id_error import (
    DeleteApiScimV2UsersByUserIdErrorBody,
    delete_api_scim_v2_users_by_user_id_error_mapper,
)
from ..errors.get_api_scim_v2_users_by_user_id_error import (
    GetApiScimV2UsersByUserIdErrorBody,
    get_api_scim_v2_users_by_user_id_error_mapper,
)
from ..errors.get_api_scim_v2_users_error import GetApiScimV2UsersErrorBody, get_api_scim_v2_users_error_mapper
from ..errors.patch_api_scim_v2_users_by_user_id_error import (
    PatchApiScimV2UsersByUserIdErrorBody,
    patch_api_scim_v2_users_by_user_id_error_mapper,
)
from ..errors.post_api_scim_v2_users_error import PostApiScimV2UsersErrorBody, post_api_scim_v2_users_error_mapper
from ..errors.put_api_scim_v2_users_by_user_id_error import (
    PutApiScimV2UsersByUserIdErrorBody,
    put_api_scim_v2_users_by_user_id_error_mapper,
)
from ..models.scim_patch import ScimPatch, ScimPatchDict
from ..models.scim_resource_type import ScimResourceType
from ..models.scim_resource_type_scim_list_response import ScimResourceTypeScimListResponse
from ..models.scim_user import ScimUser, ScimUserDict
from ..models.scim_user_scim_list_response import ScimUserScimListResponse
from ..server.server import Server


class Scim:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ScimWithRawResponse(client, server, auth)

    def delete_api_scim_v2_users_by_user_id(
        self, user_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes a user's SaaS Manager access, following the SCIM 2.0 protocol (RFC 7644). Returns 204 No Content on
        success. System-managed and EPM-managed users cannot be deleted (400).

        **Required scope:** ``Users.Write`` (Write access to users with access to SaaS Manager)

        Args:
            user_id: The user's SCIM resource ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            No Content

        Raises:
            ApiError: Bad Request Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_api_scim_v2_users_by_user_id(user_id, request_options=request_options)
        )

    def get_api_scim_v2_resource_types(
        self, *, filter_: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ScimResourceTypeScimListResponse:
        """Returns the SCIM 2.0 resource types this provider exposes (RFC 7643), in a SCIM ``ListResponse`` envelope.
        SCIM clients read this during discovery. Per the SCIM standard, supplying a ``filter`` is not permitted.

        Args:
            filter_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_api_scim_v2_resource_types(filter_=filter_, request_options=request_options)
        )

    def get_api_scim_v2_resource_types_user(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ScimResourceType:
        """Returns the SCIM 2.0 "User" resource type definition (RFC 7643).

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_api_scim_v2_resource_types_user(request_options=request_options))

    def get_api_scim_v2_users(
        self,
        *,
        start_index: int | None = 0,
        count: int | None = None,
        filter_: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ScimUserScimListResponse:
        """Lists users with SaaS Manager access, following the SCIM 2.0 protocol (RFC 7644). Results are returned in a
        SCIM ``ListResponse`` envelope (``totalResults``, ``itemsPerPage``, ``startIndex``, ``Resources``).

        Paging is SCIM-style — 1-based ``startIndex`` plus ``count`` (default and maximum 100) — not the cursor paging
        used elsewhere in the SaaS Manager API. An optional SCIM ``filter`` expression (e.g. ``userName eq
        "john.doe@example.com"``) narrows the results.

        Args:
            start_index: The 1-based index of the first result to return.
            count: The maximum number of results per page (default and maximum 100).
            filter_: An optional SCIM filter expression (`RFC 7644 §3.4.2.2
                <https://tools.ietf.org/html/rfc7644#section-3.4.2.2>`__). Examples: ``userName eq
                "john.doe@example.com"`` (a specific user); ``active eq true`` (enabled users); ``userName sw "john"``
                (user names starting with "john"); ``name.familyName eq "Smith"``.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request ``error`` is ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(
            self._with_raw_response.get_api_scim_v2_users(
                start_index=start_index, count=count, filter_=filter_, request_options=request_options
            ),
        )

    def get_api_scim_v2_users_by_user_id(
        self, user_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ScimUser:
        """Fetches a single user by SCIM resource ID, following the SCIM 2.0 protocol (RFC 7644).

        Args:
            user_id: The user's SCIM resource ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Not Found ``error`` is ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(
            self._with_raw_response.get_api_scim_v2_users_by_user_id(user_id, request_options=request_options)
        )

    def patch_api_scim_v2_users_by_user_id(
        self, user_id: UUID, body: ScimPatch | ScimPatchDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ScimUser:
        """Applies a SCIM PATCH operation set to a user, following the SCIM 2.0 protocol (RFC 7644). The request body
        must use the SCIM PatchOp schema (``urn:ietf:params:scim:api:messages:2.0:PatchOp``) and supply one or more
        ``add``/``replace``/ ``remove`` operations, each with a ``path``. ``userName`` is immutable. EPM-managed and
        system-managed users cannot be modified (403).

        **Required scope:** ``Users.Write`` (Write access to users with access to SaaS Manager)

        Args:
            user_id: The user's SCIM resource ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi |
                RawError``."""
        return unwrap(
            self._with_raw_response.patch_api_scim_v2_users_by_user_id(user_id, body, request_options=request_options)
        )

    def post_api_scim_v2_users(
        self, body: ScimUser | ScimUserDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ScimUser:
        """Creates a user, following the SCIM 2.0 protocol (RFC 7644). ``userName`` is required and must belong to a
        domain verified for your organization; it must not already be in use (a duplicate returns 409).
        Server-controlled fields (``id``, ``meta``) are ignored on the request and set by the service. Returns 201 with
        the created user and a ``Location`` header.

        **Required scope:** ``Users.Write`` (Write access to users with access to SaaS Manager)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created

        Raises:
            ApiError: Bad Request Conflict Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi |
                RawError``."""
        return unwrap(self._with_raw_response.post_api_scim_v2_users(body, request_options=request_options))

    def put_api_scim_v2_users_by_user_id(
        self, user_id: UUID, body: ScimUser | ScimUserDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ScimUser:
        """Replaces a user's attributes, following the SCIM 2.0 protocol (RFC 7644). Server-controlled fields (``id``,
        ``meta``) are ignored on the request. EPM-managed and system-managed users, and users shared across multiple
        organizations, cannot be modified (403).

        **Required scope:** ``Users.Write`` (Write access to users with access to SaaS Manager)

        Args:
            user_id: The user's SCIM resource ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Not Found Conflict Unauthorized Forbidden ``error`` is
                ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(
            self._with_raw_response.put_api_scim_v2_users_by_user_id(user_id, body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ScimWithRawResponse:
        return self._with_raw_response


class AsyncScim:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncScimWithRawResponse(client, server, auth)

    async def delete_api_scim_v2_users_by_user_id(
        self, user_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes a user's SaaS Manager access, following the SCIM 2.0 protocol (RFC 7644). Returns 204 No Content on
        success. System-managed and EPM-managed users cannot be deleted (400).

        **Required scope:** ``Users.Write`` (Write access to users with access to SaaS Manager)

        Args:
            user_id: The user's SCIM resource ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            No Content

        Raises:
            ApiError: Bad Request Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_api_scim_v2_users_by_user_id(user_id, request_options=request_options)
        )

    async def get_api_scim_v2_resource_types(
        self, *, filter_: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ScimResourceTypeScimListResponse:
        """Returns the SCIM 2.0 resource types this provider exposes (RFC 7643), in a SCIM ``ListResponse`` envelope.
        SCIM clients read this during discovery. Per the SCIM standard, supplying a ``filter`` is not permitted.

        Args:
            filter_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_api_scim_v2_resource_types(
                filter_=filter_, request_options=request_options
            ),
        )

    async def get_api_scim_v2_resource_types_user(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ScimResourceType:
        """Returns the SCIM 2.0 "User" resource type definition (RFC 7643).

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_api_scim_v2_resource_types_user(request_options=request_options)
        )

    async def get_api_scim_v2_users(
        self,
        *,
        start_index: int | None = 0,
        count: int | None = None,
        filter_: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ScimUserScimListResponse:
        """Lists users with SaaS Manager access, following the SCIM 2.0 protocol (RFC 7644). Results are returned in a
        SCIM ``ListResponse`` envelope (``totalResults``, ``itemsPerPage``, ``startIndex``, ``Resources``).

        Paging is SCIM-style — 1-based ``startIndex`` plus ``count`` (default and maximum 100) — not the cursor paging
        used elsewhere in the SaaS Manager API. An optional SCIM ``filter`` expression (e.g. ``userName eq
        "john.doe@example.com"``) narrows the results.

        Args:
            start_index: The 1-based index of the first result to return.
            count: The maximum number of results per page (default and maximum 100).
            filter_: An optional SCIM filter expression (`RFC 7644 §3.4.2.2
                <https://tools.ietf.org/html/rfc7644#section-3.4.2.2>`__). Examples: ``userName eq
                "john.doe@example.com"`` (a specific user); ``active eq true`` (enabled users); ``userName sw "john"``
                (user names starting with "john"); ``name.familyName eq "Smith"``.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request ``error`` is ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(
            await self._with_raw_response.get_api_scim_v2_users(
                start_index=start_index, count=count, filter_=filter_, request_options=request_options
            ),
        )

    async def get_api_scim_v2_users_by_user_id(
        self, user_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ScimUser:
        """Fetches a single user by SCIM resource ID, following the SCIM 2.0 protocol (RFC 7644).

        Args:
            user_id: The user's SCIM resource ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Not Found ``error`` is ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(
            await self._with_raw_response.get_api_scim_v2_users_by_user_id(user_id, request_options=request_options)
        )

    async def patch_api_scim_v2_users_by_user_id(
        self,
        user_id: UUID,
        body: ScimPatch | ScimPatchDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ScimUser:
        """Applies a SCIM PATCH operation set to a user, following the SCIM 2.0 protocol (RFC 7644). The request body
        must use the SCIM PatchOp schema (``urn:ietf:params:scim:api:messages:2.0:PatchOp``) and supply one or more
        ``add``/``replace``/ ``remove`` operations, each with a ``path``. ``userName`` is immutable. EPM-managed and
        system-managed users cannot be modified (403).

        **Required scope:** ``Users.Write`` (Write access to users with access to SaaS Manager)

        Args:
            user_id: The user's SCIM resource ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi |
                RawError``."""
        return unwrap(
            await self._with_raw_response.patch_api_scim_v2_users_by_user_id(
                user_id, body, request_options=request_options
            ),
        )

    async def post_api_scim_v2_users(
        self, body: ScimUser | ScimUserDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ScimUser:
        """Creates a user, following the SCIM 2.0 protocol (RFC 7644). ``userName`` is required and must belong to a
        domain verified for your organization; it must not already be in use (a duplicate returns 409).
        Server-controlled fields (``id``, ``meta``) are ignored on the request and set by the service. Returns 201 with
        the created user and a ``Location`` header.

        **Required scope:** ``Users.Write`` (Write access to users with access to SaaS Manager)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created

        Raises:
            ApiError: Bad Request Conflict Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi |
                RawError``."""
        return unwrap(await self._with_raw_response.post_api_scim_v2_users(body, request_options=request_options))

    async def put_api_scim_v2_users_by_user_id(
        self, user_id: UUID, body: ScimUser | ScimUserDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ScimUser:
        """Replaces a user's attributes, following the SCIM 2.0 protocol (RFC 7644). Server-controlled fields (``id``,
        ``meta``) are ignored on the request. EPM-managed and system-managed users, and users shared across multiple
        organizations, cannot be modified (403).

        **Required scope:** ``Users.Write`` (Write access to users with access to SaaS Manager)

        Args:
            user_id: The user's SCIM resource ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Not Found Conflict Unauthorized Forbidden ``error`` is
                ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(
            await self._with_raw_response.put_api_scim_v2_users_by_user_id(
                user_id, body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncScimWithRawResponse:
        return self._with_raw_response


class ScimWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_api_scim_v2_users_by_user_id(
        self, user_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteApiScimV2UsersByUserIdErrorBody]:
        """Removes a user's SaaS Manager access, following the SCIM 2.0 protocol (RFC 7644). Returns 204 No Content on
        success. System-managed and EPM-managed users cannot be deleted (400).

        **Required scope:** ``Users.Write`` (Write access to users with access to SaaS Manager)

        Args:
            user_id: The user's SCIM resource ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_saa_s_manager_applications_api("/api/scim/v2/Users/{userId}"),
            path_params=[param[UUID]("userId", user_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Users.Write")
            ),
            decoder=empty_response,
            error_mapper=delete_api_scim_v2_users_by_user_id_error_mapper,
            request_options=request_options,
        )

    def get_api_scim_v2_resource_types(
        self, *, filter_: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ScimResourceTypeScimListResponse, RawError]:
        """Returns the SCIM 2.0 resource types this provider exposes (RFC 7643), in a SCIM ``ListResponse`` envelope.
        SCIM clients read this during discovery. Per the SCIM standard, supplying a ``filter`` is not permitted.

        Args:
            filter_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/scim/v2/ResourceTypes"),
            query_params=[param[str | None]("filter", filter_)],
            decoder=json_decoder[ScimResourceTypeScimListResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_api_scim_v2_resource_types_user(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ScimResourceType, RawError]:
        """Returns the SCIM 2.0 "User" resource type definition (RFC 7643).

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/scim/v2/ResourceTypes/User"),
            decoder=json_decoder[ScimResourceType],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_api_scim_v2_users(
        self,
        *,
        start_index: int | None = 0,
        count: int | None = None,
        filter_: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ScimUserScimListResponse, GetApiScimV2UsersErrorBody]:
        """Lists users with SaaS Manager access, following the SCIM 2.0 protocol (RFC 7644). Results are returned in a
        SCIM ``ListResponse`` envelope (``totalResults``, ``itemsPerPage``, ``startIndex``, ``Resources``).

        Paging is SCIM-style — 1-based ``startIndex`` plus ``count`` (default and maximum 100) — not the cursor paging
        used elsewhere in the SaaS Manager API. An optional SCIM ``filter`` expression (e.g. ``userName eq
        "john.doe@example.com"``) narrows the results.

        Args:
            start_index: The 1-based index of the first result to return.
            count: The maximum number of results per page (default and maximum 100).
            filter_: An optional SCIM filter expression (`RFC 7644 §3.4.2.2
                <https://tools.ietf.org/html/rfc7644#section-3.4.2.2>`__). Examples: ``userName eq
                "john.doe@example.com"`` (a specific user); ``active eq true`` (enabled users); ``userName sw "john"``
                (user names starting with "john"); ``name.familyName eq "Smith"``.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/scim/v2/Users"),
            query_params=[
                param[int | None]("startIndex", start_index),
                param[int | None]("count", count),
                param[str | None]("filter", filter_),
            ],
            decoder=json_decoder[ScimUserScimListResponse],
            error_mapper=get_api_scim_v2_users_error_mapper,
            request_options=request_options,
        )

    def get_api_scim_v2_users_by_user_id(
        self, user_id: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ScimUser, GetApiScimV2UsersByUserIdErrorBody]:
        """Fetches a single user by SCIM resource ID, following the SCIM 2.0 protocol (RFC 7644).

        Args:
            user_id: The user's SCIM resource ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/scim/v2/Users/{userId}"),
            path_params=[param[UUID]("userId", user_id)],
            decoder=json_decoder[ScimUser],
            error_mapper=get_api_scim_v2_users_by_user_id_error_mapper,
            request_options=request_options,
        )

    def patch_api_scim_v2_users_by_user_id(
        self, user_id: UUID, body: ScimPatch | ScimPatchDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ScimUser, PatchApiScimV2UsersByUserIdErrorBody]:
        """Applies a SCIM PATCH operation set to a user, following the SCIM 2.0 protocol (RFC 7644). The request body
        must use the SCIM PatchOp schema (``urn:ietf:params:scim:api:messages:2.0:PatchOp``) and supply one or more
        ``add``/``replace``/ ``remove`` operations, each with a ``path``. ``userName`` is immutable. EPM-managed and
        system-managed users cannot be modified (403).

        **Required scope:** ``Users.Write`` (Write access to users with access to SaaS Manager)

        Args:
            user_id: The user's SCIM resource ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_saa_s_manager_applications_api("/api/scim/v2/Users/{userId}"),
            path_params=[param[UUID]("userId", user_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ScimPatch | ScimPatchDict](body),
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Users.Write")
            ),
            decoder=json_decoder[ScimUser],
            error_mapper=patch_api_scim_v2_users_by_user_id_error_mapper,
            request_options=request_options,
        )

    def post_api_scim_v2_users(
        self, body: ScimUser | ScimUserDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ScimUser, PostApiScimV2UsersErrorBody]:
        """Creates a user, following the SCIM 2.0 protocol (RFC 7644). ``userName`` is required and must belong to a
        domain verified for your organization; it must not already be in use (a duplicate returns 409).
        Server-controlled fields (``id``, ``meta``) are ignored on the request and set by the service. Returns 201 with
        the created user and a ``Location`` header.

        **Required scope:** ``Users.Write`` (Write access to users with access to SaaS Manager)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_saa_s_manager_applications_api("/api/scim/v2/Users"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ScimUser | ScimUserDict](body),
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Users.Write")
            ),
            decoder=json_decoder[ScimUser],
            error_mapper=post_api_scim_v2_users_error_mapper,
            request_options=request_options,
        )

    def put_api_scim_v2_users_by_user_id(
        self, user_id: UUID, body: ScimUser | ScimUserDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ScimUser, PutApiScimV2UsersByUserIdErrorBody]:
        """Replaces a user's attributes, following the SCIM 2.0 protocol (RFC 7644). Server-controlled fields (``id``,
        ``meta``) are ignored on the request. EPM-managed and system-managed users, and users shared across multiple
        organizations, cannot be modified (403).

        **Required scope:** ``Users.Write`` (Write access to users with access to SaaS Manager)

        Args:
            user_id: The user's SCIM resource ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_saa_s_manager_applications_api("/api/scim/v2/Users/{userId}"),
            path_params=[param[UUID]("userId", user_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ScimUser | ScimUserDict](body),
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Users.Write")
            ),
            decoder=json_decoder[ScimUser],
            error_mapper=put_api_scim_v2_users_by_user_id_error_mapper,
            request_options=request_options,
        )


class AsyncScimWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_api_scim_v2_users_by_user_id(
        self, user_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteApiScimV2UsersByUserIdErrorBody]:
        """Removes a user's SaaS Manager access, following the SCIM 2.0 protocol (RFC 7644). Returns 204 No Content on
        success. System-managed and EPM-managed users cannot be deleted (400).

        **Required scope:** ``Users.Write`` (Write access to users with access to SaaS Manager)

        Args:
            user_id: The user's SCIM resource ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_saa_s_manager_applications_api("/api/scim/v2/Users/{userId}"),
            path_params=[param[UUID]("userId", user_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Users.Write")
            ),
            decoder=async_empty_response,
            error_mapper=delete_api_scim_v2_users_by_user_id_error_mapper,
            request_options=request_options,
        )

    async def get_api_scim_v2_resource_types(
        self, *, filter_: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ScimResourceTypeScimListResponse, RawError]:
        """Returns the SCIM 2.0 resource types this provider exposes (RFC 7643), in a SCIM ``ListResponse`` envelope.
        SCIM clients read this during discovery. Per the SCIM standard, supplying a ``filter`` is not permitted.

        Args:
            filter_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/scim/v2/ResourceTypes"),
            query_params=[param[str | None]("filter", filter_)],
            decoder=async_json_decoder[ScimResourceTypeScimListResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_api_scim_v2_resource_types_user(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ScimResourceType, RawError]:
        """Returns the SCIM 2.0 "User" resource type definition (RFC 7643).

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/scim/v2/ResourceTypes/User"),
            decoder=async_json_decoder[ScimResourceType],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_api_scim_v2_users(
        self,
        *,
        start_index: int | None = 0,
        count: int | None = None,
        filter_: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ScimUserScimListResponse, GetApiScimV2UsersErrorBody]:
        """Lists users with SaaS Manager access, following the SCIM 2.0 protocol (RFC 7644). Results are returned in a
        SCIM ``ListResponse`` envelope (``totalResults``, ``itemsPerPage``, ``startIndex``, ``Resources``).

        Paging is SCIM-style — 1-based ``startIndex`` plus ``count`` (default and maximum 100) — not the cursor paging
        used elsewhere in the SaaS Manager API. An optional SCIM ``filter`` expression (e.g. ``userName eq
        "john.doe@example.com"``) narrows the results.

        Args:
            start_index: The 1-based index of the first result to return.
            count: The maximum number of results per page (default and maximum 100).
            filter_: An optional SCIM filter expression (`RFC 7644 §3.4.2.2
                <https://tools.ietf.org/html/rfc7644#section-3.4.2.2>`__). Examples: ``userName eq
                "john.doe@example.com"`` (a specific user); ``active eq true`` (enabled users); ``userName sw "john"``
                (user names starting with "john"); ``name.familyName eq "Smith"``.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/scim/v2/Users"),
            query_params=[
                param[int | None]("startIndex", start_index),
                param[int | None]("count", count),
                param[str | None]("filter", filter_),
            ],
            decoder=async_json_decoder[ScimUserScimListResponse],
            error_mapper=get_api_scim_v2_users_error_mapper,
            request_options=request_options,
        )

    async def get_api_scim_v2_users_by_user_id(
        self, user_id: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ScimUser, GetApiScimV2UsersByUserIdErrorBody]:
        """Fetches a single user by SCIM resource ID, following the SCIM 2.0 protocol (RFC 7644).

        Args:
            user_id: The user's SCIM resource ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/scim/v2/Users/{userId}"),
            path_params=[param[UUID]("userId", user_id)],
            decoder=async_json_decoder[ScimUser],
            error_mapper=get_api_scim_v2_users_by_user_id_error_mapper,
            request_options=request_options,
        )

    async def patch_api_scim_v2_users_by_user_id(
        self,
        user_id: UUID,
        body: ScimPatch | ScimPatchDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ScimUser, PatchApiScimV2UsersByUserIdErrorBody]:
        """Applies a SCIM PATCH operation set to a user, following the SCIM 2.0 protocol (RFC 7644). The request body
        must use the SCIM PatchOp schema (``urn:ietf:params:scim:api:messages:2.0:PatchOp``) and supply one or more
        ``add``/``replace``/ ``remove`` operations, each with a ``path``. ``userName`` is immutable. EPM-managed and
        system-managed users cannot be modified (403).

        **Required scope:** ``Users.Write`` (Write access to users with access to SaaS Manager)

        Args:
            user_id: The user's SCIM resource ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_saa_s_manager_applications_api("/api/scim/v2/Users/{userId}"),
            path_params=[param[UUID]("userId", user_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ScimPatch | ScimPatchDict](body),
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Users.Write")
            ),
            decoder=async_json_decoder[ScimUser],
            error_mapper=patch_api_scim_v2_users_by_user_id_error_mapper,
            request_options=request_options,
        )

    async def post_api_scim_v2_users(
        self, body: ScimUser | ScimUserDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ScimUser, PostApiScimV2UsersErrorBody]:
        """Creates a user, following the SCIM 2.0 protocol (RFC 7644). ``userName`` is required and must belong to a
        domain verified for your organization; it must not already be in use (a duplicate returns 409).
        Server-controlled fields (``id``, ``meta``) are ignored on the request and set by the service. Returns 201 with
        the created user and a ``Location`` header.

        **Required scope:** ``Users.Write`` (Write access to users with access to SaaS Manager)

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_saa_s_manager_applications_api("/api/scim/v2/Users"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ScimUser | ScimUserDict](body),
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Users.Write")
            ),
            decoder=async_json_decoder[ScimUser],
            error_mapper=post_api_scim_v2_users_error_mapper,
            request_options=request_options,
        )

    async def put_api_scim_v2_users_by_user_id(
        self, user_id: UUID, body: ScimUser | ScimUserDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ScimUser, PutApiScimV2UsersByUserIdErrorBody]:
        """Replaces a user's attributes, following the SCIM 2.0 protocol (RFC 7644). Server-controlled fields (``id``,
        ``meta``) are ignored on the request. EPM-managed and system-managed users, and users shared across multiple
        organizations, cannot be modified (403).

        **Required scope:** ``Users.Write`` (Write access to users with access to SaaS Manager)

        Args:
            user_id: The user's SCIM resource ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_saa_s_manager_applications_api("/api/scim/v2/Users/{userId}"),
            path_params=[param[UUID]("userId", user_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ScimUser | ScimUserDict](body),
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Users.Write")
            ),
            decoder=async_json_decoder[ScimUser],
            error_mapper=put_api_scim_v2_users_by_user_id_error_mapper,
            request_options=request_options,
        )
