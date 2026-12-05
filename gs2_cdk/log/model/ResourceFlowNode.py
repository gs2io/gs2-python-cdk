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
from .options.ResourceFlowNodeOptions import ResourceFlowNodeOptions
from .enums.ResourceFlowNodeKind import ResourceFlowNodeKind


class ResourceFlowNode:
    column: int
    kind: ResourceFlowNodeKind
    key: Optional[str] = None

    def __init__(
        self,
        column: int,
        kind: ResourceFlowNodeKind,
        options: Optional[ResourceFlowNodeOptions] = ResourceFlowNodeOptions(),
    ):
        self.column = column
        self.kind = kind
        self.key = options.key if options.key else None

    def properties(
        self,
    ) -> Dict[str, Any]:
        properties: Dict[str, Any] = {}

        if self.column is not None:
            properties["column"] = self.column
        if self.kind is not None:
            properties["kind"] = self.kind.value
        if self.key is not None:
            properties["key"] = self.key

        return properties
