from __future__ import annotations

from pydantic import ConfigDict
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, OptionalNullable, SdkBaseModel


class AuthorizationEventOutcomeDto2(SdkBaseModel):
    """Outcome information for an individual Aembit Access Authorization Event"""

    model_config = ConfigDict(extra="forbid")

    result: OptionalNullable[str] = UNSET
    """Result of an individual Aembit Access Authorization Event"""

    reason: OptionalNullable[str] = UNSET
    """Reason for the Result of an individual Aembit Access Authorization Event"""


class AuthorizationEventOutcomeDto2Dict(TypedDict):
    result: NotRequired[str | None]
    reason: NotRequired[str | None]
