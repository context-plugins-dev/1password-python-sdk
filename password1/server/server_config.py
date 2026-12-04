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


class Default1PasswordConnectServerActivityApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "http://localhost:8080"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path)


class Default1PasswordConnectServerActivityApiConfigDict(TypedDict):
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


class ServerConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    default: DefaultConfig = Field(default_factory=DefaultConfig)
    default_1_password_connect_server_activity_api: Default1PasswordConnectServerActivityApiConfig = Field(
        default_factory=Default1PasswordConnectServerActivityApiConfig
    )
    default_saa_s_manager_applications_api: DefaultSaaSManagerApplicationsApiConfig = Field(
        default_factory=DefaultSaaSManagerApplicationsApiConfig
    )
    secondary: SecondaryConfig = Field(default_factory=SecondaryConfig)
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
    secondary: NotRequired[SecondaryConfigDict]
    default_1_password_events_audit_events_api: NotRequired[Default1PasswordEventsAuditEventsApiConfigDict]


ServerConfigOrDict: TypeAlias = ServerConfig | ServerConfigDict
