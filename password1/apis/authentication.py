from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    empty_response,
    form_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.post_connect_token_error import PostConnectTokenErrorBody, post_connect_token_error_mapper
from ..models.enums.grant_type import GrantTypeOrStr
from ..models.token_response import TokenResponse
from ..server.server import Server


class Authentication:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AuthenticationWithRawResponse(client, server, auth)

    def get_connect_authorize(
        self,
        response_type: str,
        client_id: str,
        redirect_uri: str,
        scope: str,
        *,
        state: str | None = None,
        prompt: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Redirects the user to the SaaS Manager consent screen. After the user consents, the browser is redirected
        back to ``redirect_uri`` with a ``code`` (and ``state``) query parameter, which you then exchange for a token at
        ``/connect/token``. This is a browser-redirect endpoint, not a JSON API call.

        Args:
            response_type: Must be ``code``.
            client_id: The app's client ID.
            redirect_uri: The URL to redirect back to; must match a redirect URI configured on the app.
            scope: Space-separated scopes to request.
            state: An opaque value echoed back on the redirect; use it to maintain state and prevent CSRF.
            prompt: Force ``login`` (re-authenticate) or ``consent`` (re-consent).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_connect_authorize(
                response_type,
                client_id,
                redirect_uri,
                scope,
                state=state,
                prompt=prompt,
                request_options=request_options,
            ),
        )

    def post_connect_token(
        self,
        grant_type: GrantTypeOrStr,
        *,
        scope: str | None = None,
        code: str | None = None,
        redirect_uri: str | None = None,
        refresh_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> TokenResponse:
        """Exchanges client credentials (or an authorization code / refresh token) for an access token. The client ID
        and secret are sent via HTTP Basic authentication. The body is ``application/x-www-form-urlencoded``.

        - **Client Credentials:** ``grant_type=client_credentials`` (optional ``scope``).
        - **Authorization Code:** ``grant_type=authorization_code`` with ``code`` and ``redirect_uri``.
        - **Refresh:** ``grant_type=refresh_token`` with ``refresh_token`` (requires the ``offline_access`` scope).

        Args:
            grant_type: The OAuth 2.0 grant type.
            scope: Space-separated scopes to request. Defaults to all scopes configured for the app.
            code: The authorization code (Authorization Code flow).
            redirect_uri: Must match the redirect URI from the authorization request (Authorization Code flow).
            refresh_token: The refresh token (Refresh flow).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The access token.

        Raises:
            ApiError: The request was invalid (e.g. ``invalid_client``, ``invalid_scope``, ``invalid_grant``). ``error``
                is ``ConnectToken400ErrorPostConnectToken | RawError``."""
        return unwrap(
            self._with_raw_response.post_connect_token(
                grant_type,
                scope=scope,
                code=code,
                redirect_uri=redirect_uri,
                refresh_token=refresh_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AuthenticationWithRawResponse:
        return self._with_raw_response


class AsyncAuthentication:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAuthenticationWithRawResponse(client, server, auth)

    async def get_connect_authorize(
        self,
        response_type: str,
        client_id: str,
        redirect_uri: str,
        scope: str,
        *,
        state: str | None = None,
        prompt: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Redirects the user to the SaaS Manager consent screen. After the user consents, the browser is redirected
        back to ``redirect_uri`` with a ``code`` (and ``state``) query parameter, which you then exchange for a token at
        ``/connect/token``. This is a browser-redirect endpoint, not a JSON API call.

        Args:
            response_type: Must be ``code``.
            client_id: The app's client ID.
            redirect_uri: The URL to redirect back to; must match a redirect URI configured on the app.
            scope: Space-separated scopes to request.
            state: An opaque value echoed back on the redirect; use it to maintain state and prevent CSRF.
            prompt: Force ``login`` (re-authenticate) or ``consent`` (re-consent).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_connect_authorize(
                response_type,
                client_id,
                redirect_uri,
                scope,
                state=state,
                prompt=prompt,
                request_options=request_options,
            ),
        )

    async def post_connect_token(
        self,
        grant_type: GrantTypeOrStr,
        *,
        scope: str | None = None,
        code: str | None = None,
        redirect_uri: str | None = None,
        refresh_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> TokenResponse:
        """Exchanges client credentials (or an authorization code / refresh token) for an access token. The client ID
        and secret are sent via HTTP Basic authentication. The body is ``application/x-www-form-urlencoded``.

        - **Client Credentials:** ``grant_type=client_credentials`` (optional ``scope``).
        - **Authorization Code:** ``grant_type=authorization_code`` with ``code`` and ``redirect_uri``.
        - **Refresh:** ``grant_type=refresh_token`` with ``refresh_token`` (requires the ``offline_access`` scope).

        Args:
            grant_type: The OAuth 2.0 grant type.
            scope: Space-separated scopes to request. Defaults to all scopes configured for the app.
            code: The authorization code (Authorization Code flow).
            redirect_uri: Must match the redirect URI from the authorization request (Authorization Code flow).
            refresh_token: The refresh token (Refresh flow).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The access token.

        Raises:
            ApiError: The request was invalid (e.g. ``invalid_client``, ``invalid_scope``, ``invalid_grant``). ``error``
                is ``ConnectToken400ErrorPostConnectToken | RawError``."""
        return unwrap(
            await self._with_raw_response.post_connect_token(
                grant_type,
                scope=scope,
                code=code,
                redirect_uri=redirect_uri,
                refresh_token=refresh_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAuthenticationWithRawResponse:
        return self._with_raw_response


class AuthenticationWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_connect_authorize(
        self,
        response_type: str,
        client_id: str,
        redirect_uri: str,
        scope: str,
        *,
        state: str | None = None,
        prompt: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Redirects the user to the SaaS Manager consent screen. After the user consents, the browser is redirected
        back to ``redirect_uri`` with a ``code`` (and ``state``) query parameter, which you then exchange for a token at
        ``/connect/token``. This is a browser-redirect endpoint, not a JSON API call.

        Args:
            response_type: Must be ``code``.
            client_id: The app's client ID.
            redirect_uri: The URL to redirect back to; must match a redirect URI configured on the app.
            scope: Space-separated scopes to request.
            state: An opaque value echoed back on the redirect; use it to maintain state and prevent CSRF.
            prompt: Force ``login`` (re-authenticate) or ``consent`` (re-consent).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/connect/authorize"),
            query_params=[
                param[str]("response_type", response_type),
                param[str]("client_id", client_id),
                param[str]("redirect_uri", redirect_uri),
                param[str]("scope", scope),
                param[str | None]("state", state),
                param[str | None]("prompt", prompt),
            ],
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def post_connect_token(
        self,
        grant_type: GrantTypeOrStr,
        *,
        scope: str | None = None,
        code: str | None = None,
        redirect_uri: str | None = None,
        refresh_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[TokenResponse, PostConnectTokenErrorBody]:
        """Exchanges client credentials (or an authorization code / refresh token) for an access token. The client ID
        and secret are sent via HTTP Basic authentication. The body is ``application/x-www-form-urlencoded``.

        - **Client Credentials:** ``grant_type=client_credentials`` (optional ``scope``).
        - **Authorization Code:** ``grant_type=authorization_code`` with ``code`` and ``redirect_uri``.
        - **Refresh:** ``grant_type=refresh_token`` with ``refresh_token`` (requires the ``offline_access`` scope).

        Args:
            grant_type: The OAuth 2.0 grant type.
            scope: Space-separated scopes to request. Defaults to all scopes configured for the app.
            code: The authorization code (Authorization Code flow).
            redirect_uri: Must match the redirect URI from the authorization request (Authorization Code flow).
            refresh_token: The refresh token (Refresh flow).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_saa_s_manager_applications_api("/connect/token"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[GrantTypeOrStr]("grant_type", grant_type),
                param[str | None]("scope", scope),
                param[str | None]("code", code),
                param[str | None]("redirect_uri", redirect_uri),
                param[str | None]("refresh_token", refresh_token),
            ),
            auth_scheme=self._auth.client_basic_auth,
            decoder=json_decoder[TokenResponse],
            error_mapper=post_connect_token_error_mapper,
            request_options=request_options,
        )


class AsyncAuthenticationWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_connect_authorize(
        self,
        response_type: str,
        client_id: str,
        redirect_uri: str,
        scope: str,
        *,
        state: str | None = None,
        prompt: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Redirects the user to the SaaS Manager consent screen. After the user consents, the browser is redirected
        back to ``redirect_uri`` with a ``code`` (and ``state``) query parameter, which you then exchange for a token at
        ``/connect/token``. This is a browser-redirect endpoint, not a JSON API call.

        Args:
            response_type: Must be ``code``.
            client_id: The app's client ID.
            redirect_uri: The URL to redirect back to; must match a redirect URI configured on the app.
            scope: Space-separated scopes to request.
            state: An opaque value echoed back on the redirect; use it to maintain state and prevent CSRF.
            prompt: Force ``login`` (re-authenticate) or ``consent`` (re-consent).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default_saa_s_manager_applications_api("/connect/authorize"),
            query_params=[
                param[str]("response_type", response_type),
                param[str]("client_id", client_id),
                param[str]("redirect_uri", redirect_uri),
                param[str]("scope", scope),
                param[str | None]("state", state),
                param[str | None]("prompt", prompt),
            ],
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def post_connect_token(
        self,
        grant_type: GrantTypeOrStr,
        *,
        scope: str | None = None,
        code: str | None = None,
        redirect_uri: str | None = None,
        refresh_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[TokenResponse, PostConnectTokenErrorBody]:
        """Exchanges client credentials (or an authorization code / refresh token) for an access token. The client ID
        and secret are sent via HTTP Basic authentication. The body is ``application/x-www-form-urlencoded``.

        - **Client Credentials:** ``grant_type=client_credentials`` (optional ``scope``).
        - **Authorization Code:** ``grant_type=authorization_code`` with ``code`` and ``redirect_uri``.
        - **Refresh:** ``grant_type=refresh_token`` with ``refresh_token`` (requires the ``offline_access`` scope).

        Args:
            grant_type: The OAuth 2.0 grant type.
            scope: Space-separated scopes to request. Defaults to all scopes configured for the app.
            code: The authorization code (Authorization Code flow).
            redirect_uri: Must match the redirect URI from the authorization request (Authorization Code flow).
            refresh_token: The refresh token (Refresh flow).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_saa_s_manager_applications_api("/connect/token"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[GrantTypeOrStr]("grant_type", grant_type),
                param[str | None]("scope", scope),
                param[str | None]("code", code),
                param[str | None]("redirect_uri", redirect_uri),
                param[str | None]("refresh_token", refresh_token),
            ),
            auth_scheme=self._auth.client_basic_auth,
            decoder=async_json_decoder[TokenResponse],
            error_mapper=post_connect_token_error_mapper,
            request_options=request_options,
        )
