from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class WorkflowStep(SdkBaseModel):
    model_config = ConfigDict(extra="forbid")

    id: Optional[str] = UNSET
    """The step's unique ID."""

    name: Optional[str] = UNSET
    """The step's name."""

    description: Optional[str] = UNSET
    """The step's description."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The step type, e.g. "PersonFilter", "SendEmail", "Wait"."""

    start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startDate")
    """For a schedule trigger: the date the schedule starts from."""

    hour: Optional[int] = UNSET
    """For a schedule trigger: the hour of the day (0-23) the trigger runs at."""

    period: Optional[str] = UNSET
    """For a schedule trigger: the recurrence period, e.g. "Day", "Week", "Month"."""

    every_n_periods: Optional[int] = Field(default=UNSET, alias="everyNPeriods")
    """For a schedule trigger: how many periods between runs (e.g. 2 = every 2 weeks)."""

    day_of_week: Optional[str] = Field(default=UNSET, alias="dayOfWeek")
    """For a weekly schedule trigger: the day of the week, e.g. "Mon"."""


class WorkflowStepDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    type_: NotRequired[str]
    start_date: NotRequired[RFC3339DateTime]
    hour: NotRequired[int]
    period: NotRequired[str]
    every_n_periods: NotRequired[int]
    day_of_week: NotRequired[str]
