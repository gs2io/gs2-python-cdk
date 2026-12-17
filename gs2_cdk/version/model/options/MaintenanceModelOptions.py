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


class MaintenanceModelOptions:
    metadata: Optional[str]
    deny_security_policy_id: Optional[str]
    allow_user_ids: Optional[List[str]]
    
    def __init__(
        self,
        metadata: Optional[str] = None,
        deny_security_policy_id: Optional[str] = None,
        allow_user_ids: Optional[List[str]] = None,
    ):
        self.metadata = metadata
        self.deny_security_policy_id = deny_security_policy_id
        self.allow_user_ids = allow_user_ids

