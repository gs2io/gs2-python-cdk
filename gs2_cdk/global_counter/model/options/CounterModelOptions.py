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
from ....core.model import AcquireAction
from ..CounterReward import CounterReward


class CounterModelOptions:
    metadata: Optional[str]
    per_user_limit: Optional[int]
    schedule_event_id: Optional[str]
    rewards: Optional[List[CounterReward]]
    
    def __init__(
        self,
        metadata: Optional[str] = None,
        per_user_limit: Optional[int] = None,
        schedule_event_id: Optional[str] = None,
        rewards: Optional[List[CounterReward]] = None,
    ):
        self.metadata = metadata
        self.per_user_limit = per_user_limit
        self.schedule_event_id = schedule_event_id
        self.rewards = rewards

