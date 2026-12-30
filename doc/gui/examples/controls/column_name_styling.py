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

# Example for column name styling for header

import pandas as pd

from taipy.gui import Gui, Markdown

# Sample data in DataFrame format
df = pd.DataFrame(
    {"Name": ["Alice", "Bob", "Charlie"], "Age": [25, 30, 35], "Job or Occupation": ["Engineer", "Doctor", "Artist"]}
)


# Page content with table and header styling
page = Markdown(
    """
<|table|data={df}|columns={columns}|>
""",
    style={".taipy-table-name": {"color": "blue"}, ".taipy-table-job-or-occupation": {"color": "green"}},
)

if __name__ == "__main__":
    Gui(page).run(title="Column Name Styling Example")
