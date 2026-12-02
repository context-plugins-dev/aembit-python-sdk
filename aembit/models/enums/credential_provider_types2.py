from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CredentialProviderTypes2(str, Enum):
    """Type of credential being requested from your configured Credential Provider"""

    UNKNOWN = "Unknown"
    API_KEY = "ApiKey"
    USERNAME_PASSWORD = "UsernamePassword"
    GOOGLE_WORKLOAD_IDENTITY_FEDERATION = "GoogleWorkloadIdentityFederation"
    O_AUTH_TOKEN = "OAuthToken"
    AWS_STS_FEDERATION = "AwsStsFederation"
    X509_SVID = "X509Svid"

    __str__ = str.__str__


CredentialProviderTypes2OrStr: TypeAlias = Annotated[
    CredentialProviderTypes2 | str, open_enum_validator(CredentialProviderTypes2)
]
