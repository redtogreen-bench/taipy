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

import taipy as tp
import taipy.gui.builder as tgb
from taipy import Config, Orchestrator, Scope
from taipy.gui import Gui

json_config_node = Config.configure_json_data_node(
    id="json_node",
    default_path="./datanode_viewer_json.json",
    scope=Scope.GLOBAL,
)

with tgb.Page() as data_node_viewer:
    tgb.data_node(data_node="{json_data_node}")

gui = Gui(page=data_node_viewer)

if __name__ == "__main__":
    Orchestrator().run()
    json_data_node = tp.create_global_data_node(json_config_node)
    gui.run(title="Datanode Viewer - json support")
