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
from ....core.model import VerifyAction
from ....core.model import ConsumeAction
from ....core.model import AcquireAction
from ..enums.RateModelTimingType import RateModelTimingType
from ..enums.RateModelCancelMode import RateModelCancelMode


class RateModelOptions:
    metadata: Optional[str]
    verify_actions: Optional[List[VerifyAction]]
    consume_actions: Optional[List[ConsumeAction]]
    lock_time: Optional[int]
    acquire_actions: Optional[List[AcquireAction]]
    cancel_mode: Optional[RateModelCancelMode]
    cancel_acquire_actions: Optional[List[AcquireAction]]
    
    def __init__(
        self,
        metadata: Optional[str] = None,
        verify_actions: Optional[List[VerifyAction]] = None,
        consume_actions: Optional[List[ConsumeAction]] = None,
        lock_time: Optional[int] = None,
        acquire_actions: Optional[List[AcquireAction]] = None,
        cancel_mode: Optional[RateModelCancelMode] = None,
        cancel_acquire_actions: Optional[List[AcquireAction]] = None,
    ):
        self.metadata = metadata
        self.verify_actions = verify_actions
        self.consume_actions = consume_actions
        self.lock_time = lock_time
        self.acquire_actions = acquire_actions
        self.cancel_mode = cancel_mode
        self.cancel_acquire_actions = cancel_acquire_actions

