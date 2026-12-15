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
from .options.LockoutSettingOptions import LockoutSettingOptions


class LockoutSetting:
    max_failed_attempts: int
    counting_period_minutes: int
    lockout_minutes: int

    def __init__(
        self,
        max_failed_attempts: int,
        counting_period_minutes: int,
        lockout_minutes: int,
        options: Optional[LockoutSettingOptions] = LockoutSettingOptions(),
    ):
        self.max_failed_attempts = max_failed_attempts
        self.counting_period_minutes = counting_period_minutes
        self.lockout_minutes = lockout_minutes

    def properties(
        self,
    ) -> Dict[str, Any]:
        properties: Dict[str, Any] = {}

        if self.max_failed_attempts is not None:
            properties["maxFailedAttempts"] = self.max_failed_attempts
        if self.counting_period_minutes is not None:
            properties["countingPeriodMinutes"] = self.counting_period_minutes
        if self.lockout_minutes is not None:
            properties["lockoutMinutes"] = self.lockout_minutes

        return properties
