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

from taipy.gui import Markdown

from .folder1.content1 import a, update_a  # noqa: F401
from .folder1.content2 import *  # noqa: F403

page = Markdown(
    """
<|{a}|id=num_a|>
<|btna|button|on_action=update_a|id=btn_a|>
<|{b}|id=num_b|>
<|btnb|button|on_action=update_b|id=btn_b|>
"""
)
