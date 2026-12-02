from __future__ import annotations

from typing import TypeAlias

from ..log_stream_awss3_destination_dto import LogStreamAwss3DestinationDto, LogStreamAwss3DestinationDtoDict
from ..log_stream_crowdstrike_destination_dto import (
    LogStreamCrowdstrikeDestinationDto,
    LogStreamCrowdstrikeDestinationDtoDict,
)
from ..log_stream_gcs_bucket_destination_dto import (
    LogStreamGcsBucketDestinationDto,
    LogStreamGcsBucketDestinationDtoDict,
)
from ..log_stream_splunk_destination_dto import LogStreamSplunkDestinationDto, LogStreamSplunkDestinationDtoDict

ApiV1LogStreamsResponse: TypeAlias = (
    LogStreamAwss3DestinationDto
    | LogStreamGcsBucketDestinationDto
    | LogStreamCrowdstrikeDestinationDto
    | LogStreamSplunkDestinationDto
)
"""Individual Log Stream"""

ApiV1LogStreamsResponseDict: TypeAlias = (
    LogStreamAwss3DestinationDtoDict
    | LogStreamGcsBucketDestinationDtoDict
    | LogStreamCrowdstrikeDestinationDtoDict
    | LogStreamSplunkDestinationDtoDict
)
