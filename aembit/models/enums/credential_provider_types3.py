from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CredentialProviderTypes3(str, Enum):
    """Type of credential returned by your configured Credential Provider"""

    UNKNOWN = "Unknown"
    API_KEY = "ApiKey"
    USERNAME_PASSWORD = "UsernamePassword"
    GOOGLE_WORKLOAD_IDENTITY_FEDERATION = "GoogleWorkloadIdentityFederation"
    O_AUTH_TOKEN = "OAuthToken"
    AWS_STS_FEDERATION = "AwsStsFederation"
    X509_SVID = "X509Svid"

    __str__ = str.__str__


CredentialProviderTypes3OrStr: TypeAlias = Annotated[
    CredentialProviderTypes3 | str, open_enum_validator(CredentialProviderTypes3)
]
