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
from ...core.model import AcquireAction
from .CounterReward import CounterReward
from .options.CounterModelOptions import CounterModelOptions


class CounterModel:
    name: str
    minimum_shard_count: int
    metadata: Optional[str] = None
    per_user_limit: Optional[int] = None
    schedule_event_id: Optional[str] = None
    rewards: Optional[List[CounterReward]] = None

    def __init__(
        self,
        name: str,
        minimum_shard_count: int,
        options: Optional[CounterModelOptions] = CounterModelOptions(),
    ):
        self.name = name
        self.minimum_shard_count = minimum_shard_count
        self.metadata = options.metadata if options.metadata else None
        self.per_user_limit = options.per_user_limit if options.per_user_limit else None
        self.schedule_event_id = options.schedule_event_id if options.schedule_event_id else None
        self.rewards = options.rewards if options.rewards else None

    def properties(
        self,
    ) -> Dict[str, Any]:
        properties: Dict[str, Any] = {}

        if self.name is not None:
            properties["name"] = self.name
        if self.metadata is not None:
            properties["metadata"] = self.metadata
        if self.per_user_limit is not None:
            properties["perUserLimit"] = self.per_user_limit
        if self.schedule_event_id is not None:
            properties["scheduleEventId"] = self.schedule_event_id
        if self.minimum_shard_count is not None:
            properties["minimumShardCount"] = self.minimum_shard_count
        if self.rewards is not None:
            properties["rewards"] = [
                v.properties(
                )
                for v in self.rewards
            ]

        return properties
