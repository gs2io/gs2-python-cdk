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
from .options.CompletedMissionTaskOptions import CompletedMissionTaskOptions


class CompletedMissionTask:
    mission_group_name: str
    mission_task_name: str

    def __init__(
        self,
        mission_group_name: str,
        mission_task_name: str,
        options: Optional[CompletedMissionTaskOptions] = CompletedMissionTaskOptions(),
    ):
        self.mission_group_name = mission_group_name
        self.mission_task_name = mission_task_name

    def properties(
        self,
    ) -> Dict[str, Any]:
        properties: Dict[str, Any] = {}

        if self.mission_group_name is not None:
            properties["missionGroupName"] = self.mission_group_name
        if self.mission_task_name is not None:
            properties["missionTaskName"] = self.mission_task_name

        return properties
