from __future__ import annotations

from typing import TypeAlias

from ..crowd_strike_aidr_content_security_dto import (
    CrowdStrikeAidrContentSecurityDto,
    CrowdStrikeAidrContentSecurityDtoDict,
)
from .content_security_dto import ContentSecurityDto, ContentSecurityDtoDict

ContentSecurity: TypeAlias = ContentSecurityDto | CrowdStrikeAidrContentSecurityDto
"""Individual Content Security"""

ContentSecurityDict: TypeAlias = ContentSecurityDtoDict | CrowdStrikeAidrContentSecurityDtoDict
