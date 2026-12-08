from __future__ import annotations

from typing import TypeAlias

from pydantic import BaseModel, ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UrlTemplate


class DefaultConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://billing.b5test.eu/api/v1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path)


class DefaultConfigDict(TypedDict):
    base_url: NotRequired[str]


class Default1PasswordConnectActivityApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "http://localhost:8080/v1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path)


class Default1PasswordConnectActivityApiConfigDict(TypedDict):
    base_url: NotRequired[str]


class DefaultSaaSManagerApplicationsApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://app.trelica.com"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path)


class DefaultSaaSManagerApplicationsApiConfigDict(TypedDict):
    base_url: NotRequired[str]


class SecondaryConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://eu.trelica.com"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path)


class SecondaryConfigDict(TypedDict):
    base_url: NotRequired[str]


class Default1PasswordEventsAuditEventsApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://events.1password.com"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path)


class Default1PasswordEventsAuditEventsApiConfigDict(TypedDict):
    base_url: NotRequired[str]


class Secondary1PasswordConnectHealthApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "http://localhost:8080"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path)


class Secondary1PasswordConnectHealthApiConfigDict(TypedDict):
    base_url: NotRequired[str]


class ServerConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    default: DefaultConfig = Field(default_factory=DefaultConfig)
    default_1_password_connect_activity_api: Default1PasswordConnectActivityApiConfig = Field(
        default_factory=Default1PasswordConnectActivityApiConfig
    )
    default_saa_s_manager_applications_api: DefaultSaaSManagerApplicationsApiConfig = Field(
        default_factory=DefaultSaaSManagerApplicationsApiConfig
    )
    secondary: SecondaryConfig = Field(default_factory=SecondaryConfig)
    default_1_password_events_audit_events_api: Default1PasswordEventsAuditEventsApiConfig = Field(
        default_factory=Default1PasswordEventsAuditEventsApiConfig
    )
    secondary_1_password_connect_health_api: Secondary1PasswordConnectHealthApiConfig = Field(
        default_factory=Secondary1PasswordConnectHealthApiConfig
    )

    @classmethod
    def coerce(cls, value: ServerConfigOrDict | None) -> ServerConfig:
        if isinstance(value, cls):
            return value
        return cls.model_validate(value if value is not None else {})


class ServerConfigDict(TypedDict):
    default: NotRequired[DefaultConfigDict]
    default_1_password_connect_activity_api: NotRequired[Default1PasswordConnectActivityApiConfigDict]
    default_saa_s_manager_applications_api: NotRequired[DefaultSaaSManagerApplicationsApiConfigDict]
    secondary: NotRequired[SecondaryConfigDict]
    default_1_password_events_audit_events_api: NotRequired[Default1PasswordEventsAuditEventsApiConfigDict]
    secondary_1_password_connect_health_api: NotRequired[Secondary1PasswordConnectHealthApiConfigDict]


ServerConfigOrDict: TypeAlias = ServerConfig | ServerConfigDict
