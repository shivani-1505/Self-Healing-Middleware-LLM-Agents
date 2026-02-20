import sys
import os
import json

# 1. SETUP PATHS
# Change this to the actual path where you cloned ToolBench
TOOLBENCH_PATH = "/Users/bshivn/ToolBench" 
sys.path.append(TOOLBENCH_PATH)
sys.path.append(os.path.join(TOOLBENCH_PATH, "toolbench/inference"))
sys.path.append(os.path.join(os.getcwd(), "self_healing_agent"))

# 2. IMPORT TOOLBENCH & YOUR CORE
from toolbench.inference.Downstream_tasks.rapidapi import rapidapi_wrapper
from core.interceptor import ReliabilityInterceptor

# 3. CREATE THE ADAPTER
class HealedToolEnv(rapidapi_wrapper):
    """
    This class 'steals' the setup from ToolBench but 
    replaces the communication layer with your Interceptor.
    """
    def __init__(self, query_json, tool_descriptions, args, retriever=None):
        # 2. Pass everything using keyword arguments to avoid positional errors
        super().__init__(
            query_json=query_json, 
            tool_descriptions=tool_descriptions, 
            retriever=retriever, 
            args=args
        )
        
        # Initialize your local SBSA components
        # self.tool_root_dir is inherited from the base class
        self.healer = ReliabilityInterceptor(self.tool_root_dir)
        self.use_healing = True

    def _step(self, action_name, action_input):
        """
        We override the internal _step function to route 
        API calls through the SBSA Healer.
        """
        # Logic to skip healing for the "Finish" function or if healing is disabled
        if action_name == "Finish" or not self.use_healing:
            return super()._step(action_name, action_input)

        # Reconstruct the payload format ToolBench expects
        # (This is the 'Infection Point' where we protect the agent)
        for k, function in enumerate(self.functions):
            pure_api_name = self.api_name_reflect.get(function["name"], "")
            if pure_api_name.lower() == action_name.lower():
                payload = {
                    "category": self.cate_names[k],
                    "tool_name": self.tool_names[k],
                    "api_name": pure_api_name,
                    "tool_input": action_input,
                    "strip": self.observ_compress_method,
                    "toolbench_key": self.toolbench_key
                }

                # INVOQUE YOUR INTERCEPTOR
                # It will call the API, catch the 400, and heal it using SBSA
                response = self.healer.call_tool_with_healing(
                    payload=payload,
                    category=payload["category"],
                    tool_name=payload["tool_name"],
                    api_name=payload["api_name"],
                    service_url=self.service_url,
                    headers={"toolbench_key": self.toolbench_key}
                )
                
                # Standardize status codes back for ToolBench's internal tracker
                status_code = 0 if response.status_code == 200 else 11
                return json.dumps(response.json()), status_code

        return json.dumps({"error": f"No such function: {action_name}"}), 1

# 4. EXECUTION
if __name__ == "__main__":
    print("--- SBSA Healed Environment Initialized ---")
    # You can now run a ToolBench task using 'HealedToolEnv' instead of 'rapidapi_wrapper'