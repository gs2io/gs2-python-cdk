# Copyright 2016- Game Server Services, Inc. or its affiliates. All Rights
# Reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License").
# You may not use this file except in compliance with the License.
# A copy of the License is located at
#
#  http://www.apache.org/licenses/LICENSE-2.0
#
# or in the "license" file accompanying this file. This file is distributed
# on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either
# express or implied. See the License for the specific language governing
# permissions and limitations under the License.
from __future__ import annotations
from typing import *
from .options.RevocationResultOptions import RevocationResultOptions
from .enums.RevocationResultTrigger import RevocationResultTrigger
from .enums.RevocationResultStatus import RevocationResultStatus


class RevocationResult:
    schedule_key: str
    user_id: str
    type: int
    trigger: RevocationResultTrigger
    status: RevocationResultStatus
    attempts: int
    requested_at: int
    reason: Optional[str] = None
    revision: Optional[int] = None

    def __init__(
        self,
        schedule_key: str,
        user_id: str,
        type: int,
        trigger: RevocationResultTrigger,
        status: RevocationResultStatus,
        attempts: int,
        requested_at: int,
        options: Optional[RevocationResultOptions] = RevocationResultOptions(),
    ):
        self.schedule_key = schedule_key
        self.user_id = user_id
        self.type = type
        self.trigger = trigger
        self.status = status
        self.attempts = attempts
        self.requested_at = requested_at
        self.reason = options.reason if options.reason else None
        self.revision = options.revision if options.revision else None

    def properties(
        self,
    ) -> Dict[str, Any]:
        properties: Dict[str, Any] = {}

        if self.schedule_key is not None:
            properties["scheduleKey"] = self.schedule_key
        if self.user_id is not None:
            properties["userId"] = self.user_id
        if self.type is not None:
            properties["type"] = self.type
        if self.trigger is not None:
            properties["trigger"] = self.trigger.value
        if self.status is not None:
            properties["status"] = self.status.value
        if self.reason is not None:
            properties["reason"] = self.reason
        if self.attempts is not None:
            properties["attempts"] = self.attempts
        if self.requested_at is not None:
            properties["requestedAt"] = self.requested_at

        return properties
