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

import os
import typing as t


def get_style(style: t.Union[str, t.Dict[str, t.Union[str, t.Dict[str, t.Any]]]]):
    """NOT DOCUMENTED"""
    if isinstance(style, dict):
        style_arr = []
        for k, v in style.items():
            if isinstance(v, dict):
                rules = []
                for vk, vv in v.items():
                    if isinstance(vv, dict):
                        rules.append(get_style({vk: vv}))
                    else:
                        rules.append(f"{vk}:{vv};")
                if rules:
                    style_arr.append(f"{k}{{{''.join(rules)}}}")
        return os.linesep.join(style_arr) if style_arr else None
    return style
