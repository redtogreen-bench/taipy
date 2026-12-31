# Copyright 2021-2025 Avaiga Private Limited
#
# Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with
# the License. You may obtain a copy of the License at
#
#        http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software distributed under the License is distributed on
# an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the
# specific language governing permissions and limitations under the License.

import pytest

from taipy.common._modules import _assert_module_installation, _module_exists


def test_unknown_module():
    assert not _module_exists("unknown.module")


def test_known_module():
    assert _module_exists("taipy.common")


def test_dependency_installation():
    with pytest.raises(RuntimeError) as e:
        _assert_module_installation("taipy_test", "unknown_package", "unknown", "taipy_test")
    assert "pip install taipy_test[unknown]" in str(e.value)
