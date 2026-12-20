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

from ...core.func import GetAttr, Join
from .CounterModelRef import CounterModelRef
from .CounterRef import CounterRef
from ..stamp_sheet.IncreaseByUserId import IncreaseByUserId
from ..stamp_sheet.CountUpByUserId import CountUpByUserId
from ..stamp_sheet.DecreaseByUserId import DecreaseByUserId
from ..stamp_sheet.MarkReceivedByUserId import MarkReceivedByUserId
from ..stamp_sheet.VerifyCounterValueByUserId import VerifyCounterValueByUserId
from ..stamp_sheet.VerifyContributionByUserId import VerifyContributionByUserId


class NamespaceRef:
    namespace_name: str

    def __init__(
        self,
        namespace_name: str,
    ):
        self.namespace_name = namespace_name

    def counter_model(
        self,
        counter_name: str,
    ) -> CounterModelRef:
        return CounterModelRef(
            self.namespace_name,
            counter_name,
        )

    def increase(
        self,
        counter_name: str,
        value: int,
        target_id: Optional[str] = None,
        user_id: Optional[str] = "#{userId}",
    ) -> IncreaseByUserId:
        return IncreaseByUserId(
            self.namespace_name,
            counter_name,
            value,
            target_id,
            user_id,
        )

    def count_up(
        self,
        counter_name: str,
        target_id: Optional[str] = None,
        count_up_value: Optional[int] = None,
        user_id: Optional[str] = "#{userId}",
    ) -> CountUpByUserId:
        return CountUpByUserId(
            self.namespace_name,
            counter_name,
            target_id,
            count_up_value,
            user_id,
        )

    def decrease(
        self,
        counter_name: str,
        value: int,
        target_id: Optional[str] = None,
        user_id: Optional[str] = "#{userId}",
    ) -> DecreaseByUserId:
        return DecreaseByUserId(
            self.namespace_name,
            counter_name,
            value,
            target_id,
            user_id,
        )

    def mark_received(
        self,
        counter_name: str,
        threshold: int,
        target_id: Optional[str] = None,
        season: Optional[int] = None,
        user_id: Optional[str] = "#{userId}",
    ) -> MarkReceivedByUserId:
        return MarkReceivedByUserId(
            self.namespace_name,
            counter_name,
            threshold,
            target_id,
            season,
            user_id,
        )

    def verify_counter_value(
        self,
        counter_name: str,
        verify_type: str,
        target_id: Optional[str] = None,
        value: Optional[int] = None,
        multiply_value_specifying_quantity: Optional[bool] = None,
        user_id: Optional[str] = "#{userId}",
    ) -> VerifyCounterValueByUserId:
        return VerifyCounterValueByUserId(
            self.namespace_name,
            counter_name,
            verify_type,
            target_id,
            value,
            multiply_value_specifying_quantity,
            user_id,
        )

    def verify_contribution(
        self,
        counter_name: str,
        verify_type: str,
        target_id: Optional[str] = None,
        value: Optional[int] = None,
        multiply_value_specifying_quantity: Optional[bool] = None,
        user_id: Optional[str] = "#{userId}",
    ) -> VerifyContributionByUserId:
        return VerifyContributionByUserId(
            self.namespace_name,
            counter_name,
            verify_type,
            target_id,
            value,
            multiply_value_specifying_quantity,
            user_id,
        )

    def grn(
        self,
    ) -> str:
        return Join(
            ":",
            [
                "grn",
                "gs2",
                GetAttr.region(
                ).str(
                ),
                GetAttr.owner_id(
                ).str(
                ),
                "globalCounter",
                self.namespace_name,
            ],
        ).str(
        )
