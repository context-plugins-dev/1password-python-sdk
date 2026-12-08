from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.accounts import AsyncAccounts
from .apis.activity import AsyncActivity
from .apis.applications import AsyncApplications
from .apis.audit_events import AsyncAuditEvents
from .apis.audit_log import AsyncAuditLog
from .apis.authentication import AsyncAuthentication
from .apis.contracts import AsyncContracts
from .apis.devices import AsyncDevices
from .apis.files import AsyncFiles
from .apis.health import AsyncHealth
from .apis.introspection import AsyncIntrospection
from .apis.item_usages import AsyncItemUsages
from .apis.items import AsyncItems
from .apis.metrics import AsyncMetrics
from .apis.people import AsyncPeople
from .apis.scim import AsyncScim
from .apis.sign_in_attempts import AsyncSignInAttempts
from .apis.teams import AsyncTeams
from .apis.vaults import AsyncVaults
from .apis.workflows import AsyncWorkflows
from .auth import AsyncAuthSchemes, Oauth2AuthorizationCodeScope, Oauth2ClientCredentialsScope
from .base_client import DEFAULT_TIMEOUT, BasePassword1Client
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncAuthorizationCodeCredentials,
    AsyncAuthorizationCodeCredentialsOrDict,
    AsyncAuthorizationCodeTokenSource,
    AsyncBasicAuthScheme,
    AsyncBearerAuthScheme,
    AsyncClientCredentialsTokenSource,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncOAuth2RefreshableScheme,
    AsyncOAuth2Scheme,
    AsyncRawClient,
    AsyncRefreshableTokenSource,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    AsyncTokenSource,
    BasicAuthCredentials,
    BasicAuthCredentialsOrDict,
    ClientCredentials,
    ClientCredentialsOrDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    client_secret_basic,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncPassword1Client(BasePassword1Client[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        bearer_auth: str | Callable[[], Awaitable[str]] | None = None,
        connect_token: str | Callable[[], Awaitable[str]] | None = None,
        bearer_auth_1_password_connect_activity_api: str | Callable[[], Awaitable[str]] | None = None,
        oauth2_authorization_code: AsyncAuthorizationCodeCredentialsOrDict[Oauth2AuthorizationCodeScope] | None = None,
        oauth2_authorization_code_token_source: (
            AsyncRefreshableTokenSource[AsyncAuthorizationCodeCredentials[Oauth2AuthorizationCodeScope]] | None
        ) = None,
        oauth2_client_credentials: ClientCredentialsOrDict[Oauth2ClientCredentialsScope] | None = None,
        oauth2_client_credentials_token_source: (
            AsyncTokenSource[ClientCredentials[Oauth2ClientCredentialsScope]] | None
        ) = None,
        client_basic_auth: BasicAuthCredentialsOrDict | Callable[[], Awaitable[BasicAuthCredentials]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "Password1Client/1.0.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "1.0.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if bearer_auth is None:
            bearer_auth = os.environ.get("PASSWORD1_BEARER_AUTH", "").strip() or None
        if connect_token is None:
            connect_token = os.environ.get("PASSWORD1_CONNECT_TOKEN", "").strip() or None
        if bearer_auth_1_password_connect_activity_api is None:
            bearer_auth_1_password_connect_activity_api = os.environ.get(
                "PASSWORD1_BEARER_AUTH_1_PASSWORD_CONNECT_ACTIVITY_API", ""
            ).strip() or None
        if oauth2_client_credentials is None:
            oauth2_client_credentials = ClientCredentials[Oauth2ClientCredentialsScope].from_environment(
                client_id_env="PASSWORD1_OAUTH2_CLIENT_CREDENTIALS_CLIENT_ID",
                client_secret_env="PASSWORD1_OAUTH2_CLIENT_CREDENTIALS_CLIENT_SECRET",
                scopes_env="PASSWORD1_OAUTH2_CLIENT_CREDENTIALS_SCOPES",
            )
        if client_basic_auth is None:
            client_basic_auth = BasicAuthCredentials.from_environment(
                username_env="PASSWORD1_CLIENT_BASIC_AUTH_USERNAME", password_env="PASSWORD1_CLIENT_BASIC_AUTH_PASSWORD"
            )
        self._auth = AsyncAuthSchemes(
            bearer_auth=(
                AsyncBearerAuthScheme(bearer_auth) if bearer_auth is not None else UnconfiguredAuthScheme("bearer_auth")
            ),
            connect_token=(
                AsyncBearerAuthScheme(connect_token)
                if connect_token is not None
                else UnconfiguredAuthScheme("connect_token")
            ),
            bearer_auth_1_password_connect_activity_api=(
                AsyncBearerAuthScheme(bearer_auth_1_password_connect_activity_api)
                if bearer_auth_1_password_connect_activity_api is not None
                else UnconfiguredAuthScheme("bearer_auth_1_password_connect_activity_api")
            ),
            oauth2_authorization_code=(
                AsyncOAuth2RefreshableScheme(
                    credentials=AsyncAuthorizationCodeCredentials[Oauth2AuthorizationCodeScope].coerce(
                        oauth2_authorization_code,
                        default_scopes=[
                            "Apps.Read",
                            "Apps.Users.Read",
                            "Apps.Write",
                            "Assets.Read",
                            "Assets.Write",
                            "AuditLog.Read",
                            "Contracts.Read",
                            "Contracts.Write",
                            "People.Read",
                            "People.Write",
                            "Users.Read",
                            "Users.Write",
                            "Workflows.Read",
                            "Workflows.Runs.Read",
                            "Workflows.Runs.Execute",
                            "Workflows.Runs.ReadSecrets",
                            "offline_access",
                        ],
                    ),
                    source=(
                        oauth2_authorization_code_token_source
                        if oauth2_authorization_code_token_source is not None
                        else AsyncAuthorizationCodeTokenSource[Oauth2AuthorizationCodeScope](
                            client=self._raw_client,
                            authorization_url=self._server.default_saa_s_manager_applications_api("/connect/authorize"),
                            token_url=self._server.default_saa_s_manager_applications_api("/connect/token"),
                            refresh_url=self._server.default_saa_s_manager_applications_api("/connect/token"),
                            placement=client_secret_basic,
                        )
                    ),
                )
                if oauth2_authorization_code is not None
                else UnconfiguredAuthScheme("oauth2_authorization_code")
            ),
            oauth2_client_credentials=(
                AsyncOAuth2Scheme(
                    credentials=ClientCredentials[Oauth2ClientCredentialsScope].coerce(oauth2_client_credentials),
                    source=(
                        oauth2_client_credentials_token_source
                        if oauth2_client_credentials_token_source is not None
                        else AsyncClientCredentialsTokenSource[Oauth2ClientCredentialsScope](
                            client=self._raw_client,
                            token_url=self._server.default_saa_s_manager_applications_api("/connect/token"),
                            placement=client_secret_basic,
                        )
                    ),
                )
                if oauth2_client_credentials is not None
                else UnconfiguredAuthScheme("oauth2_client_credentials")
            ),
            client_basic_auth=(
                AsyncBasicAuthScheme(client_basic_auth)
                if client_basic_auth is not None
                else UnconfiguredAuthScheme("client_basic_auth")
            ),
        )

    @cached_property
    def accounts(self) -> AsyncAccounts:
        return AsyncAccounts(self._raw_client, self._server, self._auth)

    @cached_property
    def activity(self) -> AsyncActivity:
        return AsyncActivity(self._raw_client, self._server, self._auth)

    @cached_property
    def applications(self) -> AsyncApplications:
        return AsyncApplications(self._raw_client, self._server, self._auth)

    @cached_property
    def audit_events(self) -> AsyncAuditEvents:
        return AsyncAuditEvents(self._raw_client, self._server, self._auth)

    @cached_property
    def audit_log(self) -> AsyncAuditLog:
        return AsyncAuditLog(self._raw_client, self._server)

    @cached_property
    def authentication(self) -> AsyncAuthentication:
        return AsyncAuthentication(self._raw_client, self._server, self._auth)

    @cached_property
    def contracts(self) -> AsyncContracts:
        return AsyncContracts(self._raw_client, self._server, self._auth)

    @cached_property
    def devices(self) -> AsyncDevices:
        return AsyncDevices(self._raw_client, self._server, self._auth)

    @cached_property
    def files(self) -> AsyncFiles:
        return AsyncFiles(self._raw_client, self._server, self._auth)

    @cached_property
    def health(self) -> AsyncHealth:
        return AsyncHealth(self._raw_client, self._server)

    @cached_property
    def introspection(self) -> AsyncIntrospection:
        return AsyncIntrospection(self._raw_client, self._server, self._auth)

    @cached_property
    def item_usages(self) -> AsyncItemUsages:
        return AsyncItemUsages(self._raw_client, self._server, self._auth)

    @cached_property
    def items(self) -> AsyncItems:
        return AsyncItems(self._raw_client, self._server, self._auth)

    @cached_property
    def metrics(self) -> AsyncMetrics:
        return AsyncMetrics(self._raw_client, self._server)

    @cached_property
    def people(self) -> AsyncPeople:
        return AsyncPeople(self._raw_client, self._server, self._auth)

    @cached_property
    def scim(self) -> AsyncScim:
        return AsyncScim(self._raw_client, self._server, self._auth)

    @cached_property
    def sign_in_attempts(self) -> AsyncSignInAttempts:
        return AsyncSignInAttempts(self._raw_client, self._server, self._auth)

    @cached_property
    def teams(self) -> AsyncTeams:
        return AsyncTeams(self._raw_client, self._server, self._auth)

    @cached_property
    def vaults(self) -> AsyncVaults:
        return AsyncVaults(self._raw_client, self._server, self._auth)

    @cached_property
    def workflows(self) -> AsyncWorkflows:
        return AsyncWorkflows(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncPassword1Client
