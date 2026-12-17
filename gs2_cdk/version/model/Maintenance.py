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
from .options.MaintenanceOptions import MaintenanceOptions


class Maintenance:
    name: str
    stops_all_apis: bool
    metadata: Optional[str] = None
    end_at: Optional[int] = None

    def __init__(
        self,
        name: str,
        stops_all_apis: bool,
        options: Optional[MaintenanceOptions] = MaintenanceOptions(),
    ):
        self.name = name
        self.stops_all_apis = stops_all_apis
        self.metadata = options.metadata if options.metadata else None
        self.end_at = options.end_at if options.end_at else None

    def properties(
        self,
    ) -> Dict[str, Any]:
        properties: Dict[str, Any] = {}

        if self.name is not None:
            properties["name"] = self.name
        if self.metadata is not None:
            properties["metadata"] = self.metadata
        if self.stops_all_apis is not None:
            properties["stopsAllApis"] = self.stops_all_apis
        if self.end_at is not None:
            properties["endAt"] = self.end_at

        return properties
