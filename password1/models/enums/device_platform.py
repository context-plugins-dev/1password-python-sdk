from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DevicePlatform(str, Enum):
    MAC = "Mac"
    WINDOWS = "Windows"
    I_OS = "iOS"
    ANDROID = "Android"
    CHROME_OS = "ChromeOS"
    LINUX = "Linux"

    __str__ = str.__str__


DevicePlatformOrStr: TypeAlias = Annotated[DevicePlatform | str, open_enum_validator(DevicePlatform)]
