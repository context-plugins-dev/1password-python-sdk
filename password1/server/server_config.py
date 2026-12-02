from __future__ import annotations

from typing import TypeAlias

from pydantic import BaseModel, ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UrlTemplate
from .environment import Environment


class DefaultProductionConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://billing.b5test.eu/api/v1"


class DefaultProductionConfigDict(TypedDict):
    base_url: NotRequired[str]


class DefaultEnvironment2Config(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://billing.b5test.eu/api/v1"


class DefaultEnvironment2ConfigDict(TypedDict):
    base_url: NotRequired[str]


class DefaultConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    production: DefaultProductionConfig = Field(default_factory=DefaultProductionConfig)
    environment2: DefaultEnvironment2Config = Field(default_factory=DefaultEnvironment2Config)

    def resolve(self, environment: Environment, path: str) -> UrlTemplate:
        variant = self.production if environment == "production" else self.environment2
        return UrlTemplate(base_url=variant.base_url, path=path)


class DefaultConfigDict(TypedDict):
    production: NotRequired[DefaultProductionConfigDict]
    environment2: NotRequired[DefaultEnvironment2ConfigDict]


class Default1PasswordConnectServerActivityApiProductionConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "http://localhost:8080"


class Default1PasswordConnectServerActivityApiProductionConfigDict(TypedDict):
    base_url: NotRequired[str]


class Default1PasswordConnectServerActivityApiEnvironment2Config(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "http://localhost:8080"


class Default1PasswordConnectServerActivityApiEnvironment2ConfigDict(TypedDict):
    base_url: NotRequired[str]


class Default1PasswordConnectServerActivityApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    production: Default1PasswordConnectServerActivityApiProductionConfig = Field(
        default_factory=Default1PasswordConnectServerActivityApiProductionConfig
    )
    environment2: Default1PasswordConnectServerActivityApiEnvironment2Config = Field(
        default_factory=Default1PasswordConnectServerActivityApiEnvironment2Config
    )

    def resolve(self, environment: Environment, path: str) -> UrlTemplate:
        variant = self.production if environment == "production" else self.environment2
        return UrlTemplate(base_url=variant.base_url, path=path)


class Default1PasswordConnectServerActivityApiConfigDict(TypedDict):
    production: NotRequired[Default1PasswordConnectServerActivityApiProductionConfigDict]
    environment2: NotRequired[Default1PasswordConnectServerActivityApiEnvironment2ConfigDict]


class DefaultSaaSManagerApplicationsApiProductionConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://app.trelica.com"


class DefaultSaaSManagerApplicationsApiProductionConfigDict(TypedDict):
    base_url: NotRequired[str]


class DefaultSaaSManagerApplicationsApiEnvironment2Config(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://eu.trelica.com"


class DefaultSaaSManagerApplicationsApiEnvironment2ConfigDict(TypedDict):
    base_url: NotRequired[str]


class DefaultSaaSManagerApplicationsApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    production: DefaultSaaSManagerApplicationsApiProductionConfig = Field(
        default_factory=DefaultSaaSManagerApplicationsApiProductionConfig
    )
    environment2: DefaultSaaSManagerApplicationsApiEnvironment2Config = Field(
        default_factory=DefaultSaaSManagerApplicationsApiEnvironment2Config
    )

    def resolve(self, environment: Environment, path: str) -> UrlTemplate:
        variant = self.production if environment == "production" else self.environment2
        return UrlTemplate(base_url=variant.base_url, path=path)


class DefaultSaaSManagerApplicationsApiConfigDict(TypedDict):
    production: NotRequired[DefaultSaaSManagerApplicationsApiProductionConfigDict]
    environment2: NotRequired[DefaultSaaSManagerApplicationsApiEnvironment2ConfigDict]


class Default1PasswordEventsAuditEventsApiProductionConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://events.1password.com"


class Default1PasswordEventsAuditEventsApiProductionConfigDict(TypedDict):
    base_url: NotRequired[str]


class Default1PasswordEventsAuditEventsApiEnvironment2Config(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://events.1password.com"


class Default1PasswordEventsAuditEventsApiEnvironment2ConfigDict(TypedDict):
    base_url: NotRequired[str]


class Default1PasswordEventsAuditEventsApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    production: Default1PasswordEventsAuditEventsApiProductionConfig = Field(
        default_factory=Default1PasswordEventsAuditEventsApiProductionConfig
    )
    environment2: Default1PasswordEventsAuditEventsApiEnvironment2Config = Field(
        default_factory=Default1PasswordEventsAuditEventsApiEnvironment2Config
    )

    def resolve(self, environment: Environment, path: str) -> UrlTemplate:
        variant = self.production if environment == "production" else self.environment2
        return UrlTemplate(base_url=variant.base_url, path=path)


class Default1PasswordEventsAuditEventsApiConfigDict(TypedDict):
    production: NotRequired[Default1PasswordEventsAuditEventsApiProductionConfigDict]
    environment2: NotRequired[Default1PasswordEventsAuditEventsApiEnvironment2ConfigDict]


class ServerConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    default: DefaultConfig = Field(default_factory=DefaultConfig)
    default_1_password_connect_server_activity_api: Default1PasswordConnectServerActivityApiConfig = Field(
        default_factory=Default1PasswordConnectServerActivityApiConfig
    )
    default_saa_s_manager_applications_api: DefaultSaaSManagerApplicationsApiConfig = Field(
        default_factory=DefaultSaaSManagerApplicationsApiConfig
    )
    default_1_password_events_audit_events_api: Default1PasswordEventsAuditEventsApiConfig = Field(
        default_factory=Default1PasswordEventsAuditEventsApiConfig
    )

    @classmethod
    def coerce(cls, value: ServerConfigOrDict | None) -> ServerConfig:
        if isinstance(value, cls):
            return value
        return cls.model_validate(value if value is not None else {})


class ServerConfigDict(TypedDict):
    default: NotRequired[DefaultConfigDict]
    default_1_password_connect_server_activity_api: NotRequired[Default1PasswordConnectServerActivityApiConfigDict]
    default_saa_s_manager_applications_api: NotRequired[DefaultSaaSManagerApplicationsApiConfigDict]
    default_1_password_events_audit_events_api: NotRequired[Default1PasswordEventsAuditEventsApiConfigDict]


ServerConfigOrDict: TypeAlias = ServerConfig | ServerConfigDict
