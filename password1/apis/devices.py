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
    async_empty_response,
    async_json_decoder,
    empty_response,
    for_scopes,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.delete_api_assets_v1_by_id_error import (
    DeleteApiAssetsV1ByIdErrorBody,
    delete_api_assets_v1_by_id_error_mapper,
)
from ..errors.get_api_assets_v1_by_id_error import GetApiAssetsV1ByIdErrorBody, get_api_assets_v1_by_id_error_mapper
from ..errors.get_api_assets_v1_customfields_error import (
    GetApiAssetsV1CustomfieldsErrorBody,
    get_api_assets_v1_customfields_error_mapper,
)
from ..errors.get_api_assets_v1_error import GetApiAssetsV1ErrorBody, get_api_assets_v1_error_mapper
from ..errors.patch_api_assets_v1_by_id_error import (
    PatchApiAssetsV1ByIdErrorBody,
    patch_api_assets_v1_by_id_error_mapper,
)
from ..errors.put_api_assets_v1_by_id_error import PutApiAssetsV1ByIdErrorBody, put_api_assets_v1_by_id_error_mapper
from ..models.device import Device, DeviceDict
from ..models.device_custom_field_page import DeviceCustomFieldPage
from ..models.device_page import DevicePage
from ..models.device_patch import DevicePatch, DevicePatchDict
from ..server.server import Server


class Devices:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DevicesWithRawResponse(client, server, auth)

    def delete_api_assets_v1_by_id(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> None:
        """Deletes the device with the given SaaS Manager ID.

        **Required scope:** ``Assets.Write`` (Write access to devices)

        Args:
            id_: The device's SaaS Manager ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(self._with_raw_response.delete_api_assets_v1_by_id(id_, request_options=request_options))

    def get_api_assets_v1(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DevicePage:
        """Returns a paginated list of the devices in your organization. Use ``filter`` and ``q`` to narrow the results,
        and follow the ``next`` link (also provided in the ``link`` response header) to page through large result sets.

        **Required scope:** ``Assets.Read`` (Read-only access to devices)

        Args:
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``assetTag``, ``assignedTo.email``, ``assignedTo.name``, ``assignedTo.userId``,
                ``assignedToEmail``, ``createdBy.email``, ``createdBy.name``, ``createdBy.userId``, ``description``,
                ``deviceName``, ``hardwareVendor``, ``id``, ``lastModifiedBy.email``, ``lastModifiedBy.name``,
                ``lastModifiedBy.userId``, ``location.countryCode``, ``location.id``, ``location.name``,
                ``locationName``, ``modelName``, ``netPriceCurrency``, ``notes``, ``osVersion``, ``platform``,
                ``serialNumber``, ``status``, ``supplier`` - **number:** ``netPrice`` - **date:** ``createdDtm``,
                ``disposalDate``, ``enrolledDtm``, ``lastModifiedDtm``, ``lastSyncDtm``, ``lifespanExpirationDate``,
                ``purchasedDate``, ``warrantyExpirationDate`` - **boolean:** ``deleted``, ``isEncrypted`` - **custom
                fields:** ``customFields.<name>`` **Filter examples** - ``hardwareVendor co "Dell"`` — Devices whose
                vendor contains "Dell", e.g. "Dell Inc.", "Dell Boomi" - ``status eq "Deployed"`` — Deployed devices -
                ``customFields.memoryGb gt 12`` — Devices where the custom field "memoryGb" is greater than 12 - ``not
                (lastSyncDtm pr)`` — Devices with no last sync date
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
            self._with_raw_response.get_api_assets_v1(
                filter_=filter_,
                q=q,
                since=since,
                until=until,
                after=after,
                limit=limit,
                request_options=request_options,
            ),
        )

    def get_api_assets_v1_by_id(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> Device:
        """Fetches a single device by its SaaS Manager ID.

        **Required scope:** ``Assets.Read`` (Read-only access to devices)

        Args:
            id_: The device's SaaS Manager ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(self._with_raw_response.get_api_assets_v1_by_id(id_, request_options=request_options))

    def get_api_assets_v1_customfields(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DeviceCustomFieldPage:
        """Returns the device custom fields defined for your organization. Use the field ``lookupKey`` values as the
        keys of the ``customFields`` object when creating or updating a device.

        **Required scope:** ``Assets.Read`` (Read-only access to devices)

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
            self._with_raw_response.get_api_assets_v1_customfields(
                filter_=filter_,
                q=q,
                since=since,
                until=until,
                after=after,
                limit=limit,
                request_options=request_options,
            ),
        )

    def patch_api_assets_v1_by_id(
        self, id_: str, body: DevicePatch | DevicePatchDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> Device:
        """Partially updates a device: only the fields present in the request body are changed. Omitting a field leaves
        it untouched, whereas sending an explicit ``null`` clears it. At least one field must be supplied.

        **Required scope:** ``Assets.Write`` (Write access to devices)

        Args:
            id_: The device's SaaS Manager ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi |
                RawError``."""
        return unwrap(self._with_raw_response.patch_api_assets_v1_by_id(id_, body, request_options=request_options))

    def put_api_assets_v1_by_id(
        self, id_: str, body: Device | DeviceDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> Device:
        """Creates a new device, or fully replaces an existing one when an ID is supplied (in the route or in the body).
        When creating, ``hardwareVendor`` and ``modelName`` are required. Assign the device to a person with
        ``assignedToEmail`` and to a location with ``locationName`` (a location is created if needed). ``netPrice`` is
        converted to your base currency.

        **Required scope:** ``Assets.Write`` (Write access to devices)

        Args:
            id_: Optional SaaS Manager device ID to replace. If omitted a new device is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi |
                RawError``."""
        return unwrap(self._with_raw_response.put_api_assets_v1_by_id(id_, body, request_options=request_options))

    @property
    def with_raw_response(self) -> DevicesWithRawResponse:
        return self._with_raw_response


class AsyncDevices:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDevicesWithRawResponse(client, server, auth)

    async def delete_api_assets_v1_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the device with the given SaaS Manager ID.

        **Required scope:** ``Assets.Write`` (Write access to devices)

        Args:
            id_: The device's SaaS Manager ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(await self._with_raw_response.delete_api_assets_v1_by_id(id_, request_options=request_options))

    async def get_api_assets_v1(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DevicePage:
        """Returns a paginated list of the devices in your organization. Use ``filter`` and ``q`` to narrow the results,
        and follow the ``next`` link (also provided in the ``link`` response header) to page through large result sets.

        **Required scope:** ``Assets.Read`` (Read-only access to devices)

        Args:
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``assetTag``, ``assignedTo.email``, ``assignedTo.name``, ``assignedTo.userId``,
                ``assignedToEmail``, ``createdBy.email``, ``createdBy.name``, ``createdBy.userId``, ``description``,
                ``deviceName``, ``hardwareVendor``, ``id``, ``lastModifiedBy.email``, ``lastModifiedBy.name``,
                ``lastModifiedBy.userId``, ``location.countryCode``, ``location.id``, ``location.name``,
                ``locationName``, ``modelName``, ``netPriceCurrency``, ``notes``, ``osVersion``, ``platform``,
                ``serialNumber``, ``status``, ``supplier`` - **number:** ``netPrice`` - **date:** ``createdDtm``,
                ``disposalDate``, ``enrolledDtm``, ``lastModifiedDtm``, ``lastSyncDtm``, ``lifespanExpirationDate``,
                ``purchasedDate``, ``warrantyExpirationDate`` - **boolean:** ``deleted``, ``isEncrypted`` - **custom
                fields:** ``customFields.<name>`` **Filter examples** - ``hardwareVendor co "Dell"`` — Devices whose
                vendor contains "Dell", e.g. "Dell Inc.", "Dell Boomi" - ``status eq "Deployed"`` — Deployed devices -
                ``customFields.memoryGb gt 12`` — Devices where the custom field "memoryGb" is greater than 12 - ``not
                (lastSyncDtm pr)`` — Devices with no last sync date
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
            await self._with_raw_response.get_api_assets_v1(
                filter_=filter_,
                q=q,
                since=since,
                until=until,
                after=after,
                limit=limit,
                request_options=request_options,
            ),
        )

    async def get_api_assets_v1_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Device:
        """Fetches a single device by its SaaS Manager ID.

        **Required scope:** ``Assets.Read`` (Read-only access to devices)

        Args:
            id_: The device's SaaS Manager ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi | RawError``."""
        return unwrap(await self._with_raw_response.get_api_assets_v1_by_id(id_, request_options=request_options))

    async def get_api_assets_v1_customfields(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DeviceCustomFieldPage:
        """Returns the device custom fields defined for your organization. Use the field ``lookupKey`` values as the
        keys of the ``customFields`` object when creating or updating a device.

        **Required scope:** ``Assets.Read`` (Read-only access to devices)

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
            await self._with_raw_response.get_api_assets_v1_customfields(
                filter_=filter_,
                q=q,
                since=since,
                until=until,
                after=after,
                limit=limit,
                request_options=request_options,
            ),
        )

    async def patch_api_assets_v1_by_id(
        self, id_: str, body: DevicePatch | DevicePatchDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Device:
        """Partially updates a device: only the fields present in the request body are changed. Omitting a field leaves
        it untouched, whereas sending an explicit ``null`` clears it. At least one field must be supplied.

        **Required scope:** ``Assets.Write`` (Write access to devices)

        Args:
            id_: The device's SaaS Manager ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi |
                RawError``."""
        return unwrap(
            await self._with_raw_response.patch_api_assets_v1_by_id(id_, body, request_options=request_options)
        )

    async def put_api_assets_v1_by_id(
        self, id_: str, body: Device | DeviceDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Device:
        """Creates a new device, or fully replaces an existing one when an ID is supplied (in the route or in the body).
        When creating, ``hardwareVendor`` and ``modelName`` are required. Assign the device to a person with
        ``assignedToEmail`` and to a location with ``locationName`` (a location is created if needed). ``netPrice`` is
        converted to your base currency.

        **Required scope:** ``Assets.Write`` (Write access to devices)

        Args:
            id_: Optional SaaS Manager device ID to replace. If omitted a new device is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Bad Request Not Found Unauthorized Forbidden ``error`` is ``ErrorSaaSManagerApplicationsApi |
                RawError``."""
        return unwrap(await self._with_raw_response.put_api_assets_v1_by_id(id_, body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDevicesWithRawResponse:
        return self._with_raw_response


class DevicesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_api_assets_v1_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteApiAssetsV1ByIdErrorBody]:
        """Deletes the device with the given SaaS Manager ID.

        **Required scope:** ``Assets.Write`` (Write access to devices)

        Args:
            id_: The device's SaaS Manager ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_saa_s_manager_applications_api("/api/assets/v1/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Assets.Write")
            ),
            decoder=empty_response,
            error_mapper=delete_api_assets_v1_by_id_error_mapper,
            request_options=request_options,
        )

    def get_api_assets_v1(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DevicePage, GetApiAssetsV1ErrorBody]:
        """Returns a paginated list of the devices in your organization. Use ``filter`` and ``q`` to narrow the results,
        and follow the ``next`` link (also provided in the ``link`` response header) to page through large result sets.

        **Required scope:** ``Assets.Read`` (Read-only access to devices)

        Args:
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``assetTag``, ``assignedTo.email``, ``assignedTo.name``, ``assignedTo.userId``,
                ``assignedToEmail``, ``createdBy.email``, ``createdBy.name``, ``createdBy.userId``, ``description``,
                ``deviceName``, ``hardwareVendor``, ``id``, ``lastModifiedBy.email``, ``lastModifiedBy.name``,
                ``lastModifiedBy.userId``, ``location.countryCode``, ``location.id``, ``location.name``,
                ``locationName``, ``modelName``, ``netPriceCurrency``, ``notes``, ``osVersion``, ``platform``,
                ``serialNumber``, ``status``, ``supplier`` - **number:** ``netPrice`` - **date:** ``createdDtm``,
                ``disposalDate``, ``enrolledDtm``, ``lastModifiedDtm``, ``lastSyncDtm``, ``lifespanExpirationDate``,
                ``purchasedDate``, ``warrantyExpirationDate`` - **boolean:** ``deleted``, ``isEncrypted`` - **custom
                fields:** ``customFields.<name>`` **Filter examples** - ``hardwareVendor co "Dell"`` — Devices whose
                vendor contains "Dell", e.g. "Dell Inc.", "Dell Boomi" - ``status eq "Deployed"`` — Deployed devices -
                ``customFields.memoryGb gt 12`` — Devices where the custom field "memoryGb" is greater than 12 - ``not
                (lastSyncDtm pr)`` — Devices with no last sync date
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
            url_template=self._server.default_saa_s_manager_applications_api("/api/assets/v1"),
            query_params=[
                param[str | None]("filter", filter_),
                param[str | None]("q", q),
                param[RFC3339DateTime | None]("since", since),
                param[RFC3339DateTime | None]("until", until),
                param[str | None]("after", after),
                param[int | None]("limit", limit),
            ],
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Assets.Read")
            ),
            decoder=json_decoder[DevicePage],
            error_mapper=get_api_assets_v1_error_mapper,
            request_options=request_options,
        )

    def get_api_assets_v1_by_id(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Device, GetApiAssetsV1ByIdErrorBody]:
        """Fetches a single device by its SaaS Manager ID.

        **Required scope:** ``Assets.Read`` (Read-only access to devices)

        Args:
            id_: The device's SaaS Manager ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/assets/v1/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Assets.Read")
            ),
            decoder=json_decoder[Device],
            error_mapper=get_api_assets_v1_by_id_error_mapper,
            request_options=request_options,
        )

    def get_api_assets_v1_customfields(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DeviceCustomFieldPage, GetApiAssetsV1CustomfieldsErrorBody]:
        """Returns the device custom fields defined for your organization. Use the field ``lookupKey`` values as the
        keys of the ``customFields`` object when creating or updating a device.

        **Required scope:** ``Assets.Read`` (Read-only access to devices)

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
            url_template=self._server.default_saa_s_manager_applications_api("/api/assets/v1/customfields"),
            query_params=[
                param[str | None]("filter", filter_),
                param[str | None]("q", q),
                param[RFC3339DateTime | None]("since", since),
                param[RFC3339DateTime | None]("until", until),
                param[str | None]("after", after),
                param[int | None]("limit", limit),
            ],
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Assets.Read")
            ),
            decoder=json_decoder[DeviceCustomFieldPage],
            error_mapper=get_api_assets_v1_customfields_error_mapper,
            request_options=request_options,
        )

    def patch_api_assets_v1_by_id(
        self, id_: str, body: DevicePatch | DevicePatchDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Device, PatchApiAssetsV1ByIdErrorBody]:
        """Partially updates a device: only the fields present in the request body are changed. Omitting a field leaves
        it untouched, whereas sending an explicit ``null`` clears it. At least one field must be supplied.

        **Required scope:** ``Assets.Write`` (Write access to devices)

        Args:
            id_: The device's SaaS Manager ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_saa_s_manager_applications_api("/api/assets/v1/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DevicePatch | DevicePatchDict](body),
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Assets.Write")
            ),
            decoder=json_decoder[Device],
            error_mapper=patch_api_assets_v1_by_id_error_mapper,
            request_options=request_options,
        )

    def put_api_assets_v1_by_id(
        self, id_: str, body: Device | DeviceDict, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Device, PutApiAssetsV1ByIdErrorBody]:
        """Creates a new device, or fully replaces an existing one when an ID is supplied (in the route or in the body).
        When creating, ``hardwareVendor`` and ``modelName`` are required. Assign the device to a person with
        ``assignedToEmail`` and to a location with ``locationName`` (a location is created if needed). ``netPrice`` is
        converted to your base currency.

        **Required scope:** ``Assets.Write`` (Write access to devices)

        Args:
            id_: Optional SaaS Manager device ID to replace. If omitted a new device is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default_saa_s_manager_applications_api("/api/assets/v1/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Device | DeviceDict](body),
            auth_scheme=AnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Assets.Write")
            ),
            decoder=json_decoder[Device],
            error_mapper=put_api_assets_v1_by_id_error_mapper,
            request_options=request_options,
        )


class AsyncDevicesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_api_assets_v1_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteApiAssetsV1ByIdErrorBody]:
        """Deletes the device with the given SaaS Manager ID.

        **Required scope:** ``Assets.Write`` (Write access to devices)

        Args:
            id_: The device's SaaS Manager ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default_saa_s_manager_applications_api("/api/assets/v1/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Assets.Write")
            ),
            decoder=async_empty_response,
            error_mapper=delete_api_assets_v1_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_api_assets_v1(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DevicePage, GetApiAssetsV1ErrorBody]:
        """Returns a paginated list of the devices in your organization. Use ``filter`` and ``q`` to narrow the results,
        and follow the ``next`` link (also provided in the ``link`` response header) to page through large result sets.

        **Required scope:** ``Assets.Read`` (Read-only access to devices)

        Args:
            filter_: A SCIM-style filter expression restricting the items returned. See the Filtering section of the
                introduction for the operators and syntax; the filterable fields are listed per resource. **Filterable
                fields** - **string:** ``assetTag``, ``assignedTo.email``, ``assignedTo.name``, ``assignedTo.userId``,
                ``assignedToEmail``, ``createdBy.email``, ``createdBy.name``, ``createdBy.userId``, ``description``,
                ``deviceName``, ``hardwareVendor``, ``id``, ``lastModifiedBy.email``, ``lastModifiedBy.name``,
                ``lastModifiedBy.userId``, ``location.countryCode``, ``location.id``, ``location.name``,
                ``locationName``, ``modelName``, ``netPriceCurrency``, ``notes``, ``osVersion``, ``platform``,
                ``serialNumber``, ``status``, ``supplier`` - **number:** ``netPrice`` - **date:** ``createdDtm``,
                ``disposalDate``, ``enrolledDtm``, ``lastModifiedDtm``, ``lastSyncDtm``, ``lifespanExpirationDate``,
                ``purchasedDate``, ``warrantyExpirationDate`` - **boolean:** ``deleted``, ``isEncrypted`` - **custom
                fields:** ``customFields.<name>`` **Filter examples** - ``hardwareVendor co "Dell"`` — Devices whose
                vendor contains "Dell", e.g. "Dell Inc.", "Dell Boomi" - ``status eq "Deployed"`` — Deployed devices -
                ``customFields.memoryGb gt 12`` — Devices where the custom field "memoryGb" is greater than 12 - ``not
                (lastSyncDtm pr)`` — Devices with no last sync date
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
            url_template=self._server.default_saa_s_manager_applications_api("/api/assets/v1"),
            query_params=[
                param[str | None]("filter", filter_),
                param[str | None]("q", q),
                param[RFC3339DateTime | None]("since", since),
                param[RFC3339DateTime | None]("until", until),
                param[str | None]("after", after),
                param[int | None]("limit", limit),
            ],
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Assets.Read")
            ),
            decoder=async_json_decoder[DevicePage],
            error_mapper=get_api_assets_v1_error_mapper,
            request_options=request_options,
        )

    async def get_api_assets_v1_by_id(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Device, GetApiAssetsV1ByIdErrorBody]:
        """Fetches a single device by its SaaS Manager ID.

        **Required scope:** ``Assets.Read`` (Read-only access to devices)

        Args:
            id_: The device's SaaS Manager ID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/api/assets/v1/{id}"),
            path_params=[param[str]("id", id_)],
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Assets.Read")
            ),
            decoder=async_json_decoder[Device],
            error_mapper=get_api_assets_v1_by_id_error_mapper,
            request_options=request_options,
        )

    async def get_api_assets_v1_customfields(
        self,
        *,
        filter_: str | None = None,
        q: str | None = None,
        since: RFC3339DateTime | None = None,
        until: RFC3339DateTime | None = None,
        after: str | None = None,
        limit: int | None = 100,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DeviceCustomFieldPage, GetApiAssetsV1CustomfieldsErrorBody]:
        """Returns the device custom fields defined for your organization. Use the field ``lookupKey`` values as the
        keys of the ``customFields`` object when creating or updating a device.

        **Required scope:** ``Assets.Read`` (Read-only access to devices)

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
            url_template=self._server.default_saa_s_manager_applications_api("/api/assets/v1/customfields"),
            query_params=[
                param[str | None]("filter", filter_),
                param[str | None]("q", q),
                param[RFC3339DateTime | None]("since", since),
                param[RFC3339DateTime | None]("until", until),
                param[str | None]("after", after),
                param[int | None]("limit", limit),
            ],
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Assets.Read")
            ),
            decoder=async_json_decoder[DeviceCustomFieldPage],
            error_mapper=get_api_assets_v1_customfields_error_mapper,
            request_options=request_options,
        )

    async def patch_api_assets_v1_by_id(
        self, id_: str, body: DevicePatch | DevicePatchDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Device, PatchApiAssetsV1ByIdErrorBody]:
        """Partially updates a device: only the fields present in the request body are changed. Omitting a field leaves
        it untouched, whereas sending an explicit ``null`` clears it. At least one field must be supplied.

        **Required scope:** ``Assets.Write`` (Write access to devices)

        Args:
            id_: The device's SaaS Manager ID.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default_saa_s_manager_applications_api("/api/assets/v1/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DevicePatch | DevicePatchDict](body),
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Assets.Write")
            ),
            decoder=async_json_decoder[Device],
            error_mapper=patch_api_assets_v1_by_id_error_mapper,
            request_options=request_options,
        )

    async def put_api_assets_v1_by_id(
        self, id_: str, body: Device | DeviceDict, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Device, PutApiAssetsV1ByIdErrorBody]:
        """Creates a new device, or fully replaces an existing one when an ID is supplied (in the route or in the body).
        When creating, ``hardwareVendor`` and ``modelName`` are required. Assign the device to a person with
        ``assignedToEmail`` and to a location with ``locationName`` (a location is created if needed). ``netPrice`` is
        converted to your base currency.

        **Required scope:** ``Assets.Write`` (Write access to devices)

        Args:
            id_: Optional SaaS Manager device ID to replace. If omitted a new device is created.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default_saa_s_manager_applications_api("/api/assets/v1/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[Device | DeviceDict](body),
            auth_scheme=AsyncAnySchemes(
                self._auth.oauth2_authorization_code, for_scopes(self._auth.oauth2_client_credentials, "Assets.Write")
            ),
            decoder=async_json_decoder[Device],
            error_mapper=put_api_assets_v1_by_id_error_mapper,
            request_options=request_options,
        )
