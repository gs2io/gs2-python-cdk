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
from .Namespace import Namespace
from .options.NamespaceOptions import NamespaceOptions
from .RevocationResult import RevocationResult
from .options.RevocationResultOptions import RevocationResultOptions
from .enums.RevocationResultTrigger import RevocationResultTrigger
from .enums.RevocationResultStatus import RevocationResultStatus
from .TakeOverTypeModel import TakeOverTypeModel
from .options.TakeOverTypeModelOptions import TakeOverTypeModelOptions
from .enums.TakeOverTypeModelTakeOverMethod import TakeOverTypeModelTakeOverMethod
from .options.TakeOverTypeModelTakeOverMethodIsOpenIdConnectOptions import TakeOverTypeModelTakeOverMethodIsOpenIdConnectOptions
from .options.TakeOverTypeModelTakeOverMethodIsIssuedCodeOptions import TakeOverTypeModelTakeOverMethodIsIssuedCodeOptions
from .OpenIdConnectSetting import OpenIdConnectSetting
from .options.OpenIdConnectSettingOptions import OpenIdConnectSettingOptions
from .IssuedCodeSetting import IssuedCodeSetting
from .options.IssuedCodeSettingOptions import IssuedCodeSettingOptions
from .ScopeValue import ScopeValue
from .options.ScopeValueOptions import ScopeValueOptions
from .PlatformUser import PlatformUser
from .options.PlatformUserOptions import PlatformUserOptions
from .BanStatus import BanStatus
from .options.BanStatusOptions import BanStatusOptions
from .AccountDeletionSetting import AccountDeletionSetting
from .options.AccountDeletionSettingOptions import AccountDeletionSettingOptions
from .enums.AccountDeletionSettingLoginDuringGracePeriod import AccountDeletionSettingLoginDuringGracePeriod
from .enums.AccountDeletionSettingCleanUserDataScope import AccountDeletionSettingCleanUserDataScope
from .RevocationSetting import RevocationSetting
from .options.RevocationSettingOptions import RevocationSettingOptions
from .TransactionSettingV2 import TransactionSettingV2
from .options.TransactionSettingV2Options import TransactionSettingV2Options
from .CurrentMasterData import CurrentMasterData