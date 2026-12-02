from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .client_workload_details1 import ClientWorkloadDetails1, ClientWorkloadDetails1Dict


class AuthRequest(SdkBaseModel):
    """Identity and attestation information for Client Workload authentication. This request initiates a session with
    the Aembit Edge API by providing proof of workload identity via a configured Trust Provider."""

    model_config = ConfigDict(extra="forbid")

    client_id: str = Field(alias="clientId")
    """The Aembit ARN of the Trust Provider configured to attest this workload. Format:
    'aembit:{stack}:{tenant}:identity:{type}:{uuid}' Where to find it: In the Aembit Admin UI, navigate to 'Trust
    Providers', select your provider, and copy the value from the 'ID' field."""

    client: ClientWorkloadDetails1
    """Client Workload identifiers for authentication"""


class AuthRequestDict(TypedDict):
    client_id: str
    client: ClientWorkloadDetails1Dict
