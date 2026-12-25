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
from ..Reward import Reward
from ....core.model import VerifyAction
from ....core.model import ConsumeAction
from ..enums.BonusModelMode import BonusModelMode
from ..enums.BonusModelRepeat import BonusModelRepeat
from ..enums.BonusModelResetOnMissedDay import BonusModelResetOnMissedDay
from ..enums.BonusModelMissedReceiveRelief import BonusModelMissedReceiveRelief


class BonusModelOptions:
    metadata: Optional[str]
    period_event_id: Optional[str]
    reset_hour: Optional[int]
    repeat: Optional[BonusModelRepeat]
    reset_on_missed_day: Optional[BonusModelResetOnMissedDay]
    rewards: Optional[List[Reward]]
    missed_receive_relief_verify_actions: Optional[List[VerifyAction]]
    missed_receive_relief_consume_actions: Optional[List[ConsumeAction]]
    
    def __init__(
        self,
        metadata: Optional[str] = None,
        period_event_id: Optional[str] = None,
        reset_hour: Optional[int] = None,
        repeat: Optional[BonusModelRepeat] = None,
        reset_on_missed_day: Optional[BonusModelResetOnMissedDay] = None,
        rewards: Optional[List[Reward]] = None,
        missed_receive_relief_verify_actions: Optional[List[VerifyAction]] = None,
        missed_receive_relief_consume_actions: Optional[List[ConsumeAction]] = None,
    ):
        self.metadata = metadata
        self.period_event_id = period_event_id
        self.reset_hour = reset_hour
        self.repeat = repeat
        self.reset_on_missed_day = reset_on_missed_day
        self.rewards = rewards
        self.missed_receive_relief_verify_actions = missed_receive_relief_verify_actions
        self.missed_receive_relief_consume_actions = missed_receive_relief_consume_actions

