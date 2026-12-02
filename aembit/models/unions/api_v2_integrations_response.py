from __future__ import annotations

from typing import TypeAlias

from ..crowd_strike_integration_dto import CrowdStrikeIntegrationDto, CrowdStrikeIntegrationDtoDict
from ..wiz_integration_dto import WizIntegrationDto, WizIntegrationDtoDict
from .integration_v2_dto import IntegrationV2Dto, IntegrationV2DtoDict

ApiV2IntegrationsResponse: TypeAlias = (
    IntegrationV2Dto | CrowdStrikeIntegrationDto | WizIntegrationDto | IntegrationV2Dto | IntegrationV2Dto
)
"""Integration details for 3rd party data used by Access Conditions"""

ApiV2IntegrationsResponseDict: TypeAlias = (
    IntegrationV2DtoDict
    | CrowdStrikeIntegrationDtoDict
    | WizIntegrationDtoDict
    | IntegrationV2DtoDict
    | IntegrationV2DtoDict
)
