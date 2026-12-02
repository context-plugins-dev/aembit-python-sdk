from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .client_workload_details1_aembit_edge_credentials_api import (
    ClientWorkloadDetails1AembitEdgeCredentialsApi,
    ClientWorkloadDetails1AembitEdgeCredentialsApiDict,
)
from .connection_metadata1 import ConnectionMetadata1, ConnectionMetadata1Dict
from .enums.credential_provider_types2 import CredentialProviderTypes2OrStr
from .server_workload_details1 import ServerWorkloadDetails1, ServerWorkloadDetails1Dict


class CredentialsRequest(SdkBaseModel):
    """Request payload for retrieving credentials for a Client Workload"""

    model_config = ConfigDict(extra="forbid")

    client: ClientWorkloadDetails1AembitEdgeCredentialsApi
    """Identity and attestation details for the client workload requesting credentials. Populate this object with the
    same workload identity context used for /edge/v1/auth, including any platform-specific attestation fields required
    for that workload type (for example, Kubernetes service account token, OIDC identity token, or cloud instance
    attestation data). These fields are evaluated as part of access policy matching for the credentials request."""

    server: ServerWorkloadDetails1
    """Target resource details for which the credential is being requested."""

    credential_type: CredentialProviderTypes2OrStr = Field(alias="credentialType")
    """Type of credential being requested from your configured Credential Provider"""

    connection_metadata: Optional[ConnectionMetadata1] = Field(default=UNSET, alias="connectionMetadata")
    """Filter values to be used if your access policy is configured with multiple credential providers"""

    cert_signing_request: OptionalNullable[str] = Field(default=UNSET, alias="certSigningRequest")


class CredentialsRequestDict(TypedDict):
    client: ClientWorkloadDetails1AembitEdgeCredentialsApiDict
    server: ServerWorkloadDetails1Dict
    credential_type: CredentialProviderTypes2OrStr
    connection_metadata: NotRequired[ConnectionMetadata1Dict]
    cert_signing_request: NotRequired[str | None]
