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
from .options.RevocationSettingOptions import RevocationSettingOptions


class RevocationSetting:
    revoke_on_delete_take_over: bool
    revoke_on_delete_account: bool

    def __init__(
        self,
        revoke_on_delete_take_over: bool,
        revoke_on_delete_account: bool,
        options: Optional[RevocationSettingOptions] = RevocationSettingOptions(),
    ):
        self.revoke_on_delete_take_over = revoke_on_delete_take_over
        self.revoke_on_delete_account = revoke_on_delete_account

    def properties(
        self,
    ) -> Dict[str, Any]:
        properties: Dict[str, Any] = {}

        if self.revoke_on_delete_take_over is not None:
            properties["revokeOnDeleteTakeOver"] = self.revoke_on_delete_take_over
        if self.revoke_on_delete_account is not None:
            properties["revokeOnDeleteAccount"] = self.revoke_on_delete_account

        return properties
