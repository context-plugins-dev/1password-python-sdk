from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.purpose import PurposeOrStr
from .enums.type1_password_connect_items_api import Type1PasswordConnectItemsApi, Type1PasswordConnectItemsApiOrStr
from .generator_recipe import GeneratorRecipe, GeneratorRecipeDict
from .section_field import SectionField, SectionFieldDict


class FieldModel(SdkBaseModel):
    id: str
    section: Optional[SectionField] = UNSET
    type_: Type1PasswordConnectItemsApiOrStr = Field(default=Type1PasswordConnectItemsApi.STRING, alias="type")
    purpose: Optional[PurposeOrStr] = UNSET
    """Some item types, Login and Password, have fields used for autofill. This property indicates that purpose and is
    required for some item types."""

    label: Optional[str] = UNSET
    value: Optional[str] = UNSET
    generate: bool = False
    """If value is not present then a new value should be generated for this field"""

    recipe: Optional[GeneratorRecipe] = UNSET
    """The recipe is used in conjunction with the "generate" property to set the character set used to generate a new
    secure value"""

    entropy: Optional[float] = UNSET
    """For fields with a purpose of ``PASSWORD`` this is the entropy of the value"""


class FieldModelDict(TypedDict):
    id: str
    section: NotRequired[SectionFieldDict]
    type_: Type1PasswordConnectItemsApiOrStr
    purpose: NotRequired[PurposeOrStr]
    label: NotRequired[str]
    value: NotRequired[str]
    generate: NotRequired[bool]
    recipe: NotRequired[GeneratorRecipeDict]
    entropy: NotRequired[float]
