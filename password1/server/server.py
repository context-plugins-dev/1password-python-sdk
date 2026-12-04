from __future__ import annotations

from dataclasses import dataclass

from ..core import UrlTemplate
from .server_config import ServerConfig


@dataclass(frozen=True, slots=True)
class Server:
    config: ServerConfig

    def default(self, path: str) -> UrlTemplate:
        return self.config.default.resolve(path)

    def default_1_password_connect_server_activity_api(self, path: str) -> UrlTemplate:
        return self.config.default_1_password_connect_server_activity_api.resolve(path)

    def default_saa_s_manager_applications_api(self, path: str) -> UrlTemplate:
        return self.config.default_saa_s_manager_applications_api.resolve(path)

    def secondary(self, path: str) -> UrlTemplate:
        return self.config.secondary.resolve(path)

    def default_1_password_events_audit_events_api(self, path: str) -> UrlTemplate:
        return self.config.default_1_password_events_audit_events_api.resolve(path)
