from __future__ import annotations

from typing import TypeAlias

from ..crowd_strike_aidr_content_security_dto import (
    CrowdStrikeAidrContentSecurityDto,
    CrowdStrikeAidrContentSecurityDtoDict,
)
from .content_security_dto import ContentSecurityDto, ContentSecurityDtoDict

ApiV1ContentSecurityRequest: TypeAlias = ContentSecurityDto | CrowdStrikeAidrContentSecurityDto
"""Individual Content Security"""

ApiV1ContentSecurityRequestDict: TypeAlias = ContentSecurityDtoDict | CrowdStrikeAidrContentSecurityDtoDict
