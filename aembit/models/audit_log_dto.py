from __future__ import annotations

from uuid import UUID

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, RFC3339DateTime, SdkBaseModel
from .audit_actor_dto2 import AuditActorDto2, AuditActorDto2Dict
from .audit_client_dto1 import AuditClientDto1, AuditClientDto1Dict
from .audit_outcome_dto2 import AuditOutcomeDto2, AuditOutcomeDto2Dict
from .event_result_dto2 import EventResultDto2, EventResultDto2Dict


class AuditLogDto(SdkBaseModel):
    """DTO for an individual Aembit Audit Log"""

    model_config = ConfigDict(extra="forbid")

    external_id: Optional[UUID] = Field(default=UNSET, alias="externalId")
    """ID of an Aembit Audit Log"""

    resource_set_id: Optional[UUID] = Field(default=UNSET, alias="resourceSetId")
    """Resource Set ID of an Aembit Audit Log"""

    category: OptionalNullable[str] = UNSET
    """Category of an Aembit Audit Log (e.g. Users, AccessPolicies, Workloads, etc.)"""

    actor: Optional[AuditActorDto2] = UNSET
    """Actor DTO of an Aembit Audit Log"""

    activity: OptionalNullable[str] = UNSET
    """Activity of an Aembit Audit Log"""

    target: OptionalNullable[str] = UNSET
    """Target of an Aembit Audit Log"""

    client: Optional[AuditClientDto1] = UNSET
    """Remote Client DTO of an Aembit Audit Log"""

    outcome: Optional[AuditOutcomeDto2] = UNSET
    """Outcome DTO of an Aembit Audit Log"""

    trust_provider: Optional[EventResultDto2] = Field(default=UNSET, alias="trustProvider")
    """Attestation Result DTO for an AgentController of an Aembit Audit Log"""

    severity: OptionalNullable[str] = UNSET
    """Severity of an Aembit Audit Log"""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """Timestamp of when this Aembit Audit Log was created"""


class AuditLogDtoDict(TypedDict):
    external_id: NotRequired[UUID]
    resource_set_id: NotRequired[UUID]
    category: NotRequired[str | None]
    actor: NotRequired[AuditActorDto2Dict]
    activity: NotRequired[str | None]
    target: NotRequired[str | None]
    client: NotRequired[AuditClientDto1Dict]
    outcome: NotRequired[AuditOutcomeDto2Dict]
    trust_provider: NotRequired[EventResultDto2Dict]
    severity: NotRequired[str | None]
    created_at: NotRequired[RFC3339DateTime]
