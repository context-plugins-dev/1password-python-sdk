from __future__ import annotations

from dataclasses import dataclass

from ..core import UrlTemplate
from .environment import Environment
from .server_config import ServerConfig


@dataclass(frozen=True, slots=True)
class Server:
    environment: Environment
    config: ServerConfig

    def default(self, path: str) -> UrlTemplate:
        return self.config.default.resolve(self.environment, path)

    def default_1_password_connect_server_activity_api(self, path: str) -> UrlTemplate:
        return self.config.default_1_password_connect_server_activity_api.resolve(self.environment, path)

    def default_saa_s_manager_applications_api(self, path: str) -> UrlTemplate:
        return self.config.default_saa_s_manager_applications_api.resolve(self.environment, path)

    def default_1_password_events_audit_events_api(self, path: str) -> UrlTemplate:
        return self.config.default_1_password_events_audit_events_api.resolve(self.environment, path)
