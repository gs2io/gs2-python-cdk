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
from .options.ResourceFlowPivotOptions import ResourceFlowPivotOptions
from .enums.ResourceFlowPivotPivotType import ResourceFlowPivotPivotType


class ResourceFlowPivot:
    pivot_type: ResourceFlowPivotPivotType
    key: str
    units: int

    def __init__(
        self,
        pivot_type: ResourceFlowPivotPivotType,
        key: str,
        units: int,
        options: Optional[ResourceFlowPivotOptions] = ResourceFlowPivotOptions(),
    ):
        self.pivot_type = pivot_type
        self.key = key
        self.units = units

    def properties(
        self,
    ) -> Dict[str, Any]:
        properties: Dict[str, Any] = {}

        if self.pivot_type is not None:
            properties["pivotType"] = self.pivot_type.value
        if self.key is not None:
            properties["key"] = self.key
        if self.units is not None:
            properties["units"] = self.units

        return properties
