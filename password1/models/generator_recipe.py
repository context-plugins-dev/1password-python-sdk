from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.character_set import CharacterSetOrStr


class GeneratorRecipe(SdkBaseModel):
    """The recipe is used in conjunction with the "generate" property to set the character set used to generate a new
    secure value"""

    length: int = 32
    """Length of the generated value"""

    character_sets: Optional[list[CharacterSetOrStr]] = Field(default=UNSET, alias="characterSets")
    exclude_characters: Optional[str] = Field(default=UNSET, alias="excludeCharacters")
    """List of all characters that should be excluded from generated passwords."""


class GeneratorRecipeDict(TypedDict):
    length: NotRequired[int]
    character_sets: NotRequired[list[CharacterSetOrStr]]
    exclude_characters: NotRequired[str]
