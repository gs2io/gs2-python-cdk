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
from .options.MaintenanceModelOptions import MaintenanceModelOptions


class MaintenanceModel:
    name: str
    schedule_event_id: str
    metadata: Optional[str] = None
    deny_security_policy_id: Optional[str] = None
    allow_user_ids: Optional[List[str]] = None

    def __init__(
        self,
        name: str,
        schedule_event_id: str,
        options: Optional[MaintenanceModelOptions] = MaintenanceModelOptions(),
    ):
        self.name = name
        self.schedule_event_id = schedule_event_id
        self.metadata = options.metadata if options.metadata else None
        self.deny_security_policy_id = options.deny_security_policy_id if options.deny_security_policy_id else None
        self.allow_user_ids = options.allow_user_ids if options.allow_user_ids else None

    def properties(
        self,
    ) -> Dict[str, Any]:
        properties: Dict[str, Any] = {}

        if self.name is not None:
            properties["name"] = self.name
        if self.metadata is not None:
            properties["metadata"] = self.metadata
        if self.schedule_event_id is not None:
            properties["scheduleEventId"] = self.schedule_event_id
        if self.deny_security_policy_id is not None:
            properties["denySecurityPolicyId"] = self.deny_security_policy_id
        if self.allow_user_ids is not None:
            properties["allowUserIds"] = self.allow_user_ids

        return properties
