from __future__ import annotations

from typing import TypeAlias

from ..crowd_strike_access_condition_dto import CrowdStrikeAccessConditionDto, CrowdStrikeAccessConditionDtoDict
from ..geo_ip_access_condition_dto import GeoIpAccessConditionDto, GeoIpAccessConditionDtoDict
from ..time_access_condition_dto import TimeAccessConditionDto, TimeAccessConditionDtoDict
from ..wiz_access_condition_dto import WizAccessConditionDto, WizAccessConditionDtoDict
from .access_condition_v2_dto import AccessConditionV2Dto, AccessConditionV2DtoDict

ApiV2AccessConditionsRequest: TypeAlias = (
    AccessConditionV2Dto
    | CrowdStrikeAccessConditionDto
    | WizAccessConditionDto
    | GeoIpAccessConditionDto
    | TimeAccessConditionDto
)

ApiV2AccessConditionsRequestDict: TypeAlias = (
    AccessConditionV2DtoDict
    | CrowdStrikeAccessConditionDtoDict
    | WizAccessConditionDtoDict
    | GeoIpAccessConditionDtoDict
    | TimeAccessConditionDtoDict
)
