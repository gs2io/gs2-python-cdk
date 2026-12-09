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
from ..Attribute import Attribute


class PlayerOptions:
    attributes: Optional[List[Attribute]]
    deny_user_ids: Optional[List[str]]
    black_list_hashes: Optional[str]
    
    def __init__(
        self,
        attributes: Optional[List[Attribute]] = None,
        deny_user_ids: Optional[List[str]] = None,
        black_list_hashes: Optional[str] = None,
    ):
        self.attributes = attributes
        self.deny_user_ids = deny_user_ids
        self.black_list_hashes = black_list_hashes

