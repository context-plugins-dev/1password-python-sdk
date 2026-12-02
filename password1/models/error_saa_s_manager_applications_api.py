from __future__ import annotations

from typing import Any

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ErrorSaaSManagerApplicationsApi(SdkBaseModel):
    """An error response (RFC 7807 problem details)."""

    model_config = ConfigDict(extra="forbid")

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """A URI reference identifying the problem type."""

    title: Optional[str] = UNSET
    """A short, human-readable summary of the problem."""

    status: Optional[int] = UNSET
    """The HTTP status code."""

    detail: Optional[str] = UNSET
    """A human-readable explanation specific to this occurrence of the problem."""

    errors: Optional[dict[str, Any]] = UNSET
    """Validation errors keyed by field name. Present on 400 responses."""

    trace_id: Optional[str] = Field(default=UNSET, alias="traceId")
    """A trace identifier for correlating the error with SaaS Manager support."""


class ErrorSaaSManagerApplicationsApiDict(TypedDict):
    type_: NotRequired[str]
    title: NotRequired[str]
    status: NotRequired[int]
    detail: NotRequired[str]
    errors: NotRequired[dict[str, Any]]
    trace_id: NotRequired[str]
