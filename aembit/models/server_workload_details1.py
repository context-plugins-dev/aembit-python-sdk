from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .enums.transport_protocol2 import TransportProtocol2OrStr


class ServerWorkloadDetails1(SdkBaseModel):
    """Target resource details for which the credential is being requested."""

    model_config = ConfigDict(extra="forbid")

    transport_protocol: Optional[TransportProtocol2OrStr] = Field(default=UNSET, alias="transportProtocol")
    """The protocol used to connect to the target resource. Default is TCP."""

    host: OptionalNullable[str] = UNSET
    """The hostname, IP address, or FQDN of the target resource"""

    port: Optional[int] = UNSET
    """The port number of the target resource."""


class ServerWorkloadDetails1Dict(TypedDict):
    transport_protocol: NotRequired[TransportProtocol2OrStr]
    host: NotRequired[str | None]
    port: NotRequired[int]
