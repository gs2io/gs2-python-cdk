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

from ....core.model import CdkResource, Stack
from ....core.func import GetAttr
from ....core.model import TransactionSetting
from ..TransactionSettingV2 import TransactionSettingV2
from ....core.model import ScriptSetting
from ....core.model import LogSetting
from ..enums.NamespaceSupportSpeculativeExecution import NamespaceSupportSpeculativeExecution


class NamespaceOptions:
    description: Optional[str]
    support_speculative_execution: Optional[NamespaceSupportSpeculativeExecution]
    # @deprecated
    transaction_setting: Optional[TransactionSetting]
    transaction_setting_v2: Optional[TransactionSettingV2]
    start_script: Optional[ScriptSetting]
    pass_script: Optional[ScriptSetting]
    error_script: Optional[ScriptSetting]
    lowest_state_machine_version: Optional[int]
    allow_delete_status: Optional[bool]
    log_setting: Optional[LogSetting]
    
    def __init__(
        self,
        description: Optional[str] = None,
        support_speculative_execution: Optional[NamespaceSupportSpeculativeExecution] = None,
        transaction_setting: Optional[TransactionSetting] = None,
        transaction_setting_v2: Optional[TransactionSettingV2] = None,
        start_script: Optional[ScriptSetting] = None,
        pass_script: Optional[ScriptSetting] = None,
        error_script: Optional[ScriptSetting] = None,
        lowest_state_machine_version: Optional[int] = None,
        allow_delete_status: Optional[bool] = None,
        log_setting: Optional[LogSetting] = None,
    ):
        self.description = description
        self.support_speculative_execution = support_speculative_execution
        self.transaction_setting = transaction_setting
        self.transaction_setting_v2 = transaction_setting_v2
        self.start_script = start_script
        self.pass_script = pass_script
        self.error_script = error_script
        self.lowest_state_machine_version = lowest_state_machine_version
        self.allow_delete_status = allow_delete_status
        self.log_setting = log_setting

