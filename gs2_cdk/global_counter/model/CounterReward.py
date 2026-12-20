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
from .options.CounterRewardOptions import CounterRewardOptions


class CounterReward:
    threshold: int
    minimum_contribution: int
    acquire_actions: Optional[List[AcquireAction]] = None

    def __init__(
        self,
        threshold: int,
        minimum_contribution: int,
        options: Optional[CounterRewardOptions] = CounterRewardOptions(),
    ):
        self.threshold = threshold
        self.minimum_contribution = minimum_contribution
        self.acquire_actions = options.acquire_actions if options.acquire_actions else None

    def properties(
        self,
    ) -> Dict[str, Any]:
        properties: Dict[str, Any] = {}

        if self.threshold is not None:
            properties["threshold"] = self.threshold
        if self.acquire_actions is not None:
            properties["acquireActions"] = [
                v.properties(
                )
                for v in self.acquire_actions
            ]
        if self.minimum_contribution is not None:
            properties["minimumContribution"] = self.minimum_contribution

        return properties
