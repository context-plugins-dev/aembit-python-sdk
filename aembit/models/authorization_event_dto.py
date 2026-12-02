from __future__ import annotations

from pydantic import ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, OptionalNullable, SdkBaseModel
from .authorization_event_atttestation_result_dto import (
    AuthorizationEventAtttestationResultDto,
    AuthorizationEventAtttestationResultDtoDict,
)
from .authorization_event_cp_result_dto2 import AuthorizationEventCpResultDto2, AuthorizationEventCpResultDto2Dict
from .authorization_event_data_meta_dto2 import AuthorizationEventDataMetaDto2, AuthorizationEventDataMetaDto2Dict
from .authorization_event_entity_result_dto import (
    AuthorizationEventEntityResultDto,
    AuthorizationEventEntityResultDtoDict,
)
from .authorization_event_entity_result_dto2 import (
    AuthorizationEventEntityResultDto2,
    AuthorizationEventEntityResultDto2Dict,
)
from .authorization_event_entity_result_dto4 import (
    AuthorizationEventEntityResultDto4,
    AuthorizationEventEntityResultDto4Dict,
)
from .authorization_event_entity_result_dto7 import (
    AuthorizationEventEntityResultDto7,
    AuthorizationEventEntityResultDto7Dict,
)
from .authorization_event_environment_data_dto import (
    AuthorizationEventEnvironmentDataDto,
    AuthorizationEventEnvironmentDataDtoDict,
)
from .authorization_event_outcome_dto2 import AuthorizationEventOutcomeDto2, AuthorizationEventOutcomeDto2Dict
from .client_request_dto2 import ClientRequestDto2, ClientRequestDto2Dict


class AuthorizationEventDto(SdkBaseModel):
    """An individual Aembit Access Authorization Event"""

    model_config = ConfigDict(extra="forbid")

    authorization_chain: OptionalNullable[list[str]] = Field(default=UNSET, alias="authorizationChain")
    meta: Optional[AuthorizationEventDataMetaDto2] = UNSET
    """Metadata for an individual Aembit Access Authorization Event"""

    outcome: Optional[AuthorizationEventOutcomeDto2] = UNSET
    """Outcome information for an individual Aembit Access Authorization Event"""

    client_request: Optional[ClientRequestDto2] = Field(default=UNSET, alias="clientRequest")
    """Client Request information for an individual Aembit Access Authorization Event"""

    environment: Optional[AuthorizationEventEnvironmentDataDto] = UNSET
    client_workload: Optional[AuthorizationEventEntityResultDto7] = Field(default=UNSET, alias="clientWorkload")
    """Client Workload information for an individual Aembit Access Authorization Event"""

    client_workloads: OptionalNullable[list[AuthorizationEventEntityResultDto]] = Field(
        default=UNSET, alias="clientWorkloads"
    )
    """Client Workload information for an individual Aembit Access Authorization Event"""

    server_workload: Optional[AuthorizationEventEntityResultDto2] = Field(default=UNSET, alias="serverWorkload")
    """Server Workload information for an individual Aembit Access Authorization Event"""

    server_workloads: OptionalNullable[list[AuthorizationEventEntityResultDto]] = Field(
        default=UNSET, alias="serverWorkloads"
    )
    """Server Workload information for an individual Aembit Access Authorization Event"""

    access_policy: Optional[AuthorizationEventEntityResultDto4] = Field(default=UNSET, alias="accessPolicy")
    """Access Policy information for an individual Aembit Access Authorization Event"""

    access_policies: OptionalNullable[list[AuthorizationEventEntityResultDto]] = Field(
        default=UNSET, alias="accessPolicies"
    )
    """Access Policy information for an individual Aembit Access Authorization Event"""

    trust_providers: OptionalNullable[list[AuthorizationEventAtttestationResultDto]] = Field(
        default=UNSET, alias="trustProviders"
    )
    """Trust Provider information for an individual Aembit Access Authorization Event"""

    access_conditions: OptionalNullable[list[AuthorizationEventAtttestationResultDto]] = Field(
        default=UNSET, alias="accessConditions"
    )
    """Access Condition information for an individual Aembit Access Authorization Event"""

    content_security: OptionalNullable[list[AuthorizationEventAtttestationResultDto]] = Field(
        default=UNSET, alias="contentSecurity"
    )
    """Content Security information for an individual Aembit Access Authorization Event"""

    credential_provider: Optional[AuthorizationEventCpResultDto2] = Field(default=UNSET, alias="credentialProvider")
    """Credential Provider information for an individual Aembit Access Authorization Event"""

    user: OptionalNullable[str] = UNSET
    """User information of the Aembit Access Authorization Event"""


class AuthorizationEventDtoDict(TypedDict):
    authorization_chain: NotRequired[list[str] | None]
    meta: NotRequired[AuthorizationEventDataMetaDto2Dict]
    outcome: NotRequired[AuthorizationEventOutcomeDto2Dict]
    client_request: NotRequired[ClientRequestDto2Dict]
    environment: NotRequired[AuthorizationEventEnvironmentDataDtoDict]
    client_workload: NotRequired[AuthorizationEventEntityResultDto7Dict]
    client_workloads: NotRequired[list[AuthorizationEventEntityResultDtoDict] | None]
    server_workload: NotRequired[AuthorizationEventEntityResultDto2Dict]
    server_workloads: NotRequired[list[AuthorizationEventEntityResultDtoDict] | None]
    access_policy: NotRequired[AuthorizationEventEntityResultDto4Dict]
    access_policies: NotRequired[list[AuthorizationEventEntityResultDtoDict] | None]
    trust_providers: NotRequired[list[AuthorizationEventAtttestationResultDtoDict] | None]
    access_conditions: NotRequired[list[AuthorizationEventAtttestationResultDtoDict] | None]
    content_security: NotRequired[list[AuthorizationEventAtttestationResultDtoDict] | None]
    credential_provider: NotRequired[AuthorizationEventCpResultDto2Dict]
    user: NotRequired[str | None]
