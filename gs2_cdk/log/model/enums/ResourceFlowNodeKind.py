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




class ResourceFlowNodeKind:
    value: str
    PIVOT: 'ResourceFlowNodeKind'
    RESOURCE: 'ResourceFlowNodeKind'
    PROCESS: 'ResourceFlowNodeKind'
    RESOURCE_GROUP: 'ResourceFlowNodeKind'
    PROCESS_GROUP: 'ResourceFlowNodeKind'
    OTHER: 'ResourceFlowNodeKind'
    NOTHING: 'ResourceFlowNodeKind'
    BALANCE: 'ResourceFlowNodeKind'
    CONTEXT: 'ResourceFlowNodeKind'
    CONTEXT_GROUP: 'ResourceFlowNodeKind'

    def __init__(
        self,
        value: str,
    ):
        self.value = value


ResourceFlowNodeKind.PIVOT = ResourceFlowNodeKind("pivot")
ResourceFlowNodeKind.RESOURCE = ResourceFlowNodeKind("resource")
ResourceFlowNodeKind.PROCESS = ResourceFlowNodeKind("process")
ResourceFlowNodeKind.RESOURCE_GROUP = ResourceFlowNodeKind("resourceGroup")
ResourceFlowNodeKind.PROCESS_GROUP = ResourceFlowNodeKind("processGroup")
ResourceFlowNodeKind.OTHER = ResourceFlowNodeKind("other")
ResourceFlowNodeKind.NOTHING = ResourceFlowNodeKind("nothing")
ResourceFlowNodeKind.BALANCE = ResourceFlowNodeKind("balance")
ResourceFlowNodeKind.CONTEXT = ResourceFlowNodeKind("context")
ResourceFlowNodeKind.CONTEXT_GROUP = ResourceFlowNodeKind("contextGroup")
