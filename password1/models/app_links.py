from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AppLinks(SdkBaseModel):
    """Links to pages containing application details"""

    model_config = ConfigDict(extra="forbid")

    application: Optional[str] = UNSET
    """The application url, typically the sign on page"""

    blog: Optional[str] = UNSET
    """Official application blog url"""

    help: Optional[str] = UNSET
    """The url of the application's documentation or help"""

    home_page: Optional[str] = Field(default=UNSET, alias="homePage")
    """The home page for the application"""

    pricing: Optional[str] = UNSET
    """A page with application pricing details"""

    privacy_policy: Optional[str] = Field(default=UNSET, alias="privacyPolicy")
    """A page containing application's privacy policy"""

    security: Optional[str] = UNSET
    """A page containing security information for the application"""

    sign_up: Optional[str] = Field(default=UNSET, alias="signUp")
    """The application's sign up page"""

    terms_of_service: Optional[str] = Field(default=UNSET, alias="termsOfService")
    """The application's terms and conditions page. Never read, much like this text"""


class AppLinksDict(TypedDict):
    application: NotRequired[str]
    blog: NotRequired[str]
    help: NotRequired[str]
    home_page: NotRequired[str]
    pricing: NotRequired[str]
    privacy_policy: NotRequired[str]
    security: NotRequired[str]
    sign_up: NotRequired[str]
    terms_of_service: NotRequired[str]
