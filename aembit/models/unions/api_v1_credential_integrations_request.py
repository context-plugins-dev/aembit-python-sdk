from __future__ import annotations

from typing import TypeAlias

from ..aws_iam_role_cpi_dto import AwsIamRoleCpiDto, AwsIamRoleCpiDtoDict
from ..azure_entra_federation_credential_provider_integration_dto import (
    AzureEntraFederationCredentialProviderIntegrationDto,
    AzureEntraFederationCredentialProviderIntegrationDtoDict,
)
from ..git_lab_credential_provider_integration_dto import (
    GitLabCredentialProviderIntegrationDto,
    GitLabCredentialProviderIntegrationDtoDict,
)
from .credential_provider_integration_dto import CredentialProviderIntegrationDto, CredentialProviderIntegrationDtoDict

ApiV1CredentialIntegrationsRequest: TypeAlias = (
    CredentialProviderIntegrationDto
    | GitLabCredentialProviderIntegrationDto
    | AwsIamRoleCpiDto
    | AzureEntraFederationCredentialProviderIntegrationDto
)
"""Individual Credential Provider Integration"""

ApiV1CredentialIntegrationsRequestDict: TypeAlias = (
    CredentialProviderIntegrationDtoDict
    | GitLabCredentialProviderIntegrationDtoDict
    | AwsIamRoleCpiDtoDict
    | AzureEntraFederationCredentialProviderIntegrationDtoDict
)
