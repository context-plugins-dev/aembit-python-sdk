from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .user_agent_dto2 import UserAgentDto2, UserAgentDto2Dict


class AuditClientDto(SdkBaseModel):
    """DTO for the Client details of an Aembit Audit Log"""

    model_config = ConfigDict(extra="forbid")

    ip_address: OptionalNullable[str] = Field(default=UNSET, alias="ipAddress")
    """IP Address of the remote client"""

    user_agent: Optional[UserAgentDto2] = Field(default=UNSET, alias="userAgent")
    """HTTP User Agent of the remote client"""


class AuditClientDtoDict(TypedDict):
    ip_address: NotRequired[str | None]
    user_agent: NotRequired[UserAgentDto2Dict]
