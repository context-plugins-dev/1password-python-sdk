from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.purpose import PurposeOrStr
from .enums.type import TypeOrStr
from .generator_recipe import GeneratorRecipe, GeneratorRecipeDict
from .section_ref import SectionRef, SectionRefDict


class FieldModel(SdkBaseModel):
    """Represents a field within an item that stores a value such as a username, password, or other data."""

    id: Optional[str] = UNSET
    """The unique identifier for the field."""

    section: Optional[SectionRef] = UNSET
    """A reference to a section within an item."""

    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="type")
    """The type of the field."""

    purpose: Optional[PurposeOrStr] = UNSET
    """The purpose of the field, indicating its role within the item."""

    label: Optional[str] = UNSET
    """The human-readable label for the field."""

    value: Optional[str] = UNSET
    """The value stored in the field."""

    generate: Optional[bool] = UNSET
    """Whether the field value should be auto-generated."""

    entropy: Optional[float] = UNSET
    """The entropy (strength) of the generated value."""

    recipe: Optional[GeneratorRecipe] = UNSET
    """Configuration for generating a random value for a field, such as password length and character types."""


class FieldModelDict(TypedDict):
    id: NotRequired[str]
    section: NotRequired[SectionRefDict]
    type_: NotRequired[TypeOrStr]
    purpose: NotRequired[PurposeOrStr]
    label: NotRequired[str]
    value: NotRequired[str]
    generate: NotRequired[bool]
    entropy: NotRequired[float]
    recipe: NotRequired[GeneratorRecipeDict]
