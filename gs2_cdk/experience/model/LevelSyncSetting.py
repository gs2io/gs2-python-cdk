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
from .options.LevelSyncSettingOptions import LevelSyncSettingOptions
from .enums.LevelSyncSettingExceedRankCap import LevelSyncSettingExceedRankCap


class LevelSyncSetting:
    source_count: int
    initial_capacity: int
    max_capacity: int
    exceed_rank_cap: LevelSyncSettingExceedRankCap

    def __init__(
        self,
        source_count: int,
        initial_capacity: int,
        max_capacity: int,
        exceed_rank_cap: LevelSyncSettingExceedRankCap,
        options: Optional[LevelSyncSettingOptions] = LevelSyncSettingOptions(),
    ):
        self.source_count = source_count
        self.initial_capacity = initial_capacity
        self.max_capacity = max_capacity
        self.exceed_rank_cap = exceed_rank_cap

    def properties(
        self,
    ) -> Dict[str, Any]:
        properties: Dict[str, Any] = {}

        if self.source_count is not None:
            properties["sourceCount"] = self.source_count
        if self.initial_capacity is not None:
            properties["initialCapacity"] = self.initial_capacity
        if self.max_capacity is not None:
            properties["maxCapacity"] = self.max_capacity
        if self.exceed_rank_cap is not None:
            properties["exceedRankCap"] = self.exceed_rank_cap.value

        return properties
