from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.character_set import CharacterSetOrStr


class GeneratorRecipe(SdkBaseModel):
    """Configuration for generating a random value for a field, such as password length and character types."""

    length: Optional[int] = UNSET
    """The length of the generated value."""

    character_sets: Optional[list[CharacterSetOrStr]] = Field(default=UNSET, alias="characterSets")
    """The character sets to use when generating the value."""

    exclude_characters: Optional[str] = Field(default=UNSET, alias="excludeCharacters")
    """Characters to exclude from the generated value."""


class GeneratorRecipeDict(TypedDict):
    length: NotRequired[int]
    character_sets: NotRequired[list[CharacterSetOrStr]]
    exclude_characters: NotRequired[str]
