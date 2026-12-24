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
from .options.RankingResetOptions import RankingResetOptions
from .enums.RankingResetRankingType import RankingResetRankingType


class RankingReset:
    ranking_type: RankingResetRankingType
    ranking_name: str
    season: int
    reset_at: int
    generation: int
    cleaned_generation: int

    def __init__(
        self,
        ranking_type: RankingResetRankingType,
        ranking_name: str,
        season: int,
        reset_at: int,
        generation: int,
        cleaned_generation: int,
        options: Optional[RankingResetOptions] = RankingResetOptions(),
    ):
        self.ranking_type = ranking_type
        self.ranking_name = ranking_name
        self.season = season
        self.reset_at = reset_at
        self.generation = generation
        self.cleaned_generation = cleaned_generation

    def properties(
        self,
    ) -> Dict[str, Any]:
        properties: Dict[str, Any] = {}

        if self.ranking_type is not None:
            properties["rankingType"] = self.ranking_type.value
        if self.ranking_name is not None:
            properties["rankingName"] = self.ranking_name
        if self.season is not None:
            properties["season"] = self.season
        if self.reset_at is not None:
            properties["resetAt"] = self.reset_at
        if self.generation is not None:
            properties["generation"] = self.generation
        if self.cleaned_generation is not None:
            properties["cleanedGeneration"] = self.cleaned_generation

        return properties
