from __future__ import annotations

from typing import TypeAlias

from ..oidc_identity_provider_dto import OidcIdentityProviderDto, OidcIdentityProviderDtoDict
from ..saml_identity_provider_dto import SamlIdentityProviderDto, SamlIdentityProviderDtoDict
from .sso_identity_provider_dto import SsoIdentityProviderDto, SsoIdentityProviderDtoDict

ApiV1SsoIdpsRequest: TypeAlias = SsoIdentityProviderDto | SamlIdentityProviderDto | OidcIdentityProviderDto
"""Individual SSO Identity Provider"""

ApiV1SsoIdpsRequestDict: TypeAlias = (
    SsoIdentityProviderDtoDict | SamlIdentityProviderDtoDict | OidcIdentityProviderDtoDict
)
