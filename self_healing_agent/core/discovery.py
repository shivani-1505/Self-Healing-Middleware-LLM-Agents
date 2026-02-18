import json
import os

class ToolBenchDiscovery:
    def __init__(self, tool_root_dir="data/toolenv/tools/"):
        self.tool_root_dir = tool_root_dir

    def get_live_schema(self, category, tool_name):
        """
        Fetches the official JSON schema from the ToolBench dataset.
        """
        # ToolBench often uses lowercase for file lookups
        category = category.strip()
        tool_name = tool_name.strip()
        
        json_path = os.path.join(self.tool_root_dir, category, f"{tool_name}.json")
        
        if not os.path.exists(json_path):
            # Try lowercase fallback if the first attempt fails
            json_path = os.path.join(self.tool_root_dir, category, f"{tool_name.lower()}.json")

        if os.path.exists(json_path):
            with open(json_path, 'r') as f:
                return json.load(f)
        else:
            print(f"--- [Discovery] Error: Schema not found at {json_path} ---")
            return None