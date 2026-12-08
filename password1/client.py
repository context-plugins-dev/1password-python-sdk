from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.accounts import Accounts
from .apis.activity import Activity
from .apis.applications import Applications
from .apis.audit_events import AuditEvents
from .apis.audit_log import AuditLog
from .apis.authentication import Authentication
from .apis.contracts import Contracts
from .apis.devices import Devices
from .apis.files import Files
from .apis.health import Health
from .apis.introspection import Introspection
from .apis.item_usages import ItemUsages
from .apis.items import Items
from .apis.metrics import Metrics
from .apis.people import People
from .apis.scim import Scim
from .apis.sign_in_attempts import SignInAttempts
from .apis.teams import Teams
from .apis.vaults import Vaults
from .apis.workflows import Workflows
from .auth import AuthSchemes, Oauth2AuthorizationCodeScope, Oauth2ClientCredentialsScope
from .base_client import DEFAULT_TIMEOUT, BasePassword1Client
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AuthorizationCodeCredentials,
    AuthorizationCodeCredentialsOrDict,
    AuthorizationCodeTokenSource,
    BasicAuthCredentials,
    BasicAuthCredentialsOrDict,
    BasicAuthScheme,
    BearerAuthScheme,
    ClientCredentials,
    ClientCredentialsOrDict,
    ClientCredentialsTokenSource,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    OAuth2RefreshableScheme,
    OAuth2Scheme,
    RawClient,
    RefreshableTokenSource,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    TokenSource,
    UnconfiguredAuthScheme,
    client_secret_basic,
    param,
)
from .server.server_config import ServerConfigOrDict


class Password1Client(BasePassword1Client[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        bearer_auth: str | Callable[[], str] | None = None,
        connect_token: str | Callable[[], str] | None = None,
        bearer_auth_1_password_connect_activity_api: str | Callable[[], str] | None = None,
        oauth2_authorization_code: AuthorizationCodeCredentialsOrDict[Oauth2AuthorizationCodeScope] | None = None,
        oauth2_authorization_code_token_source: (
            RefreshableTokenSource[AuthorizationCodeCredentials[Oauth2AuthorizationCodeScope]] | None
        ) = None,
        oauth2_client_credentials: ClientCredentialsOrDict[Oauth2ClientCredentialsScope] | None = None,
        oauth2_client_credentials_token_source: (
            TokenSource[ClientCredentials[Oauth2ClientCredentialsScope]] | None
        ) = None,
        client_basic_auth: BasicAuthCredentialsOrDict | Callable[[], BasicAuthCredentials] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            bearer_auth=(
                BearerAuthScheme(bearer_auth) if bearer_auth is not None else UnconfiguredAuthScheme("bearer_auth")
            ),
            connect_token=(
                BearerAuthScheme(connect_token)
                if connect_token is not None
                else UnconfiguredAuthScheme("connect_token")
            ),
            bearer_auth_1_password_connect_activity_api=(
                BearerAuthScheme(bearer_auth_1_password_connect_activity_api)
                if bearer_auth_1_password_connect_activity_api is not None
                else UnconfiguredAuthScheme("bearer_auth_1_password_connect_activity_api")
            ),
            oauth2_authorization_code=(
                OAuth2RefreshableScheme(
                    credentials=AuthorizationCodeCredentials[Oauth2AuthorizationCodeScope].coerce(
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
                        else AuthorizationCodeTokenSource[Oauth2AuthorizationCodeScope](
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
                OAuth2Scheme(
                    credentials=ClientCredentials[Oauth2ClientCredentialsScope].coerce(oauth2_client_credentials),
                    source=(
                        oauth2_client_credentials_token_source
                        if oauth2_client_credentials_token_source is not None
                        else ClientCredentialsTokenSource[Oauth2ClientCredentialsScope](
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
                BasicAuthScheme(client_basic_auth)
                if client_basic_auth is not None
                else UnconfiguredAuthScheme("client_basic_auth")
            ),
        )

    @cached_property
    def accounts(self) -> Accounts:
        return Accounts(self._raw_client, self._server, self._auth)

    @cached_property
    def activity(self) -> Activity:
        return Activity(self._raw_client, self._server, self._auth)

    @cached_property
    def applications(self) -> Applications:
        return Applications(self._raw_client, self._server, self._auth)

    @cached_property
    def audit_events(self) -> AuditEvents:
        return AuditEvents(self._raw_client, self._server, self._auth)

    @cached_property
    def audit_log(self) -> AuditLog:
        return AuditLog(self._raw_client, self._server)

    @cached_property
    def authentication(self) -> Authentication:
        return Authentication(self._raw_client, self._server, self._auth)

    @cached_property
    def contracts(self) -> Contracts:
        return Contracts(self._raw_client, self._server, self._auth)

    @cached_property
    def devices(self) -> Devices:
        return Devices(self._raw_client, self._server, self._auth)

    @cached_property
    def files(self) -> Files:
        return Files(self._raw_client, self._server, self._auth)

    @cached_property
    def health(self) -> Health:
        return Health(self._raw_client, self._server)

    @cached_property
    def introspection(self) -> Introspection:
        return Introspection(self._raw_client, self._server, self._auth)

    @cached_property
    def item_usages(self) -> ItemUsages:
        return ItemUsages(self._raw_client, self._server, self._auth)

    @cached_property
    def items(self) -> Items:
        return Items(self._raw_client, self._server, self._auth)

    @cached_property
    def metrics(self) -> Metrics:
        return Metrics(self._raw_client, self._server)

    @cached_property
    def people(self) -> People:
        return People(self._raw_client, self._server, self._auth)

    @cached_property
    def scim(self) -> Scim:
        return Scim(self._raw_client, self._server, self._auth)

    @cached_property
    def sign_in_attempts(self) -> SignInAttempts:
        return SignInAttempts(self._raw_client, self._server, self._auth)

    @cached_property
    def teams(self) -> Teams:
        return Teams(self._raw_client, self._server, self._auth)

    @cached_property
    def vaults(self) -> Vaults:
        return Vaults(self._raw_client, self._server, self._auth)

    @cached_property
    def workflows(self) -> Workflows:
        return Workflows(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = Password1Client
