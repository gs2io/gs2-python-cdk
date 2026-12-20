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


class CounterOptions:
    target_id: Optional[str]
    seen_shard_values: Optional[List[int]]
    aggregated_at: Optional[int]
    aggregating_until: Optional[int]
    revision: Optional[int]
    
    def __init__(
        self,
        target_id: Optional[str] = None,
        seen_shard_values: Optional[List[int]] = None,
        aggregated_at: Optional[int] = None,
        aggregating_until: Optional[int] = None,
        revision: Optional[int] = None,
    ):
        self.target_id = target_id
        self.seen_shard_values = seen_shard_values
        self.aggregated_at = aggregated_at
        self.aggregating_until = aggregating_until
        self.revision = revision

