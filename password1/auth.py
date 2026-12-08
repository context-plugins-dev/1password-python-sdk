from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, TypeAlias

from .core import AsyncAuthScheme, AuthScheme


@dataclass(frozen=True, slots=True, kw_only=True)
class AuthSchemes:
    bearer_auth: AuthScheme
    connect_token: AuthScheme
    bearer_auth_1_password_connect_activity_api: AuthScheme
    oauth2_authorization_code: AuthScheme
    oauth2_client_credentials: AuthScheme
    client_basic_auth: AuthScheme


@dataclass(frozen=True, slots=True, kw_only=True)
class AsyncAuthSchemes:
    bearer_auth: AsyncAuthScheme
    connect_token: AsyncAuthScheme
    bearer_auth_1_password_connect_activity_api: AsyncAuthScheme
    oauth2_authorization_code: AsyncAuthScheme
    oauth2_client_credentials: AsyncAuthScheme
    client_basic_auth: AsyncAuthScheme


Oauth2AuthorizationCodeScope: TypeAlias = Literal[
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
]
"""``Apps.Read``: Read-only access to applications. ``Apps.Users.Read``: Read-only access to application accounts.
``Apps.Write``: Write access to applications. ``Assets.Read``: Read-only access to devices. ``Assets.Write``: Write
access to devices. ``AuditLog.Read``: Read-only access to the audit log. ``Contracts.Read``: Read-only access to
contracts. ``Contracts.Write``: Write access to contracts. ``People.Read``: Read-only access to people and teams.
``People.Write``: Write access to people and teams. ``Users.Read``: Read-only access to users with access to SaaS
Manager. ``Users.Write``: Write access to users with access to SaaS Manager. ``Workflows.Read``: Read-only access to
workflow definitions. ``Workflows.Runs.Read``: Read-only access to workflow runs. ``Workflows.Runs.Execute``: Execute
workflow run actions. ``Workflows.Runs.ReadSecrets``: Read workflow run secrets. ``offline_access``: Issue a refresh
token alongside the access token (Authorization Code flow)."""

Oauth2ClientCredentialsScope: TypeAlias = Literal[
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
]
"""``Apps.Read``: Read-only access to applications. ``Apps.Users.Read``: Read-only access to application accounts.
``Apps.Write``: Write access to applications. ``Assets.Read``: Read-only access to devices. ``Assets.Write``: Write
access to devices. ``AuditLog.Read``: Read-only access to the audit log. ``Contracts.Read``: Read-only access to
contracts. ``Contracts.Write``: Write access to contracts. ``People.Read``: Read-only access to people and teams.
``People.Write``: Write access to people and teams. ``Users.Read``: Read-only access to users with access to SaaS
Manager. ``Users.Write``: Write access to users with access to SaaS Manager. ``Workflows.Read``: Read-only access to
workflow definitions. ``Workflows.Runs.Read``: Read-only access to workflow runs. ``Workflows.Runs.Execute``: Execute
workflow run actions. ``Workflows.Runs.ReadSecrets``: Read workflow run secrets. ``offline_access``: Issue a refresh
token alongside the access token (Authorization Code flow)."""
