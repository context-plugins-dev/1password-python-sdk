from __future__ import annotations

from uuid import UUID

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.feature import FeatureOrStr


class TokenIntrospection(SdkBaseModel):
    """Information about the bearer token used for authentication."""

    uuid: Optional[UUID] = UNSET
    """The unique identifier of the token."""

    features: Optional[list[FeatureOrStr]] = UNSET
    """The features and permissions the token has access to."""


class TokenIntrospectionDict(TypedDict):
    uuid: NotRequired[UUID]
    features: NotRequired[list[FeatureOrStr]]
