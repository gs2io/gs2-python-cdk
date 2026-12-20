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
from .options.CounterOptions import CounterOptions


class Counter:
    counter_name: str
    season: int
    value: int
    shard_count: int
    max_shard_count: int
    write_rate: float
    target_id: Optional[str] = None
    seen_shard_values: Optional[List[int]] = None
    aggregated_at: Optional[int] = None
    aggregating_until: Optional[int] = None
    revision: Optional[int] = None

    def __init__(
        self,
        counter_name: str,
        season: int,
        value: int,
        shard_count: int,
        max_shard_count: int,
        write_rate: float,
        options: Optional[CounterOptions] = CounterOptions(),
    ):
        self.counter_name = counter_name
        self.season = season
        self.value = value
        self.shard_count = shard_count
        self.max_shard_count = max_shard_count
        self.write_rate = write_rate
        self.target_id = options.target_id if options.target_id else None
        self.seen_shard_values = options.seen_shard_values if options.seen_shard_values else None
        self.aggregated_at = options.aggregated_at if options.aggregated_at else None
        self.aggregating_until = options.aggregating_until if options.aggregating_until else None
        self.revision = options.revision if options.revision else None

    def properties(
        self,
    ) -> Dict[str, Any]:
        properties: Dict[str, Any] = {}

        if self.counter_name is not None:
            properties["counterName"] = self.counter_name
        if self.target_id is not None:
            properties["targetId"] = self.target_id
        if self.season is not None:
            properties["season"] = self.season
        if self.value is not None:
            properties["value"] = self.value
        if self.shard_count is not None:
            properties["shardCount"] = self.shard_count
        if self.max_shard_count is not None:
            properties["maxShardCount"] = self.max_shard_count
        if self.seen_shard_values is not None:
            properties["seenShardValues"] = self.seen_shard_values
        if self.write_rate is not None:
            properties["writeRate"] = self.write_rate
        if self.aggregated_at is not None:
            properties["aggregatedAt"] = self.aggregated_at
        if self.aggregating_until is not None:
            properties["aggregatingUntil"] = self.aggregating_until

        return properties
