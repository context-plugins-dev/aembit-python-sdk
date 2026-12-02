from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TransportProtocol2(str, Enum):
    """The protocol used to connect to the target resource. Default is TCP."""

    TCP = "TCP"

    __str__ = str.__str__


TransportProtocol2OrStr: TypeAlias = Annotated[TransportProtocol2 | str, open_enum_validator(TransportProtocol2)]
