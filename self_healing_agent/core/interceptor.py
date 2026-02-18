import json
import requests
from .sbsa_engine import SBSAEngine
from .discovery import ToolBenchDiscovery

class ReliabilityInterceptor:
    def __init__(self, tool_root_dir):
        self.engine = SBSAEngine()
        self.discovery = ToolBenchDiscovery(tool_root_dir)

    def call_tool_with_healing(self, payload, category, tool_name, api_name, service_url, headers):
        # FIX 1: Add the mandatory 'strip' field required by the ToolBench server
        if "strip" not in payload:
            payload["strip"] = "truncate"

        # Attempt 1: The Original Call
        response = requests.post(service_url, json=payload, headers=headers, timeout=15)
        
        is_error = False
        if response.status_code != 200:
            is_error = True
        else:
            try:
                res_json = response.json()
                # Catch both explicit errors and "Field required" validation errors
                if ("error" in res_json and res_json["error"]) or "detail" in res_json:
                    is_error = True
            except:
                is_error = False

        if is_error:
            print(f"--- [SBSA] Drift/Error Detected in {api_name}! Starting Discovery ---")
            
            full_tool_json = self.discovery.get_live_schema(category, tool_name)
            
            if full_tool_json:
                # FIX 2: Case-Insensitive matching to find the API metadata
                api_metadata = next((api for api in full_tool_json.get("api_list", []) 
                                   if api["name"].lower() == api_name.lower()), None)
                
                if api_metadata:
                    live_keys = [p["name"] for p in api_metadata.get("required_parameters", [])]
                    
                    # Ensure agent_input is a dictionary
                    agent_input = payload.get("tool_input", {})
                    if isinstance(agent_input, str):
                        try:
                            agent_input = json.loads(agent_input)
                        except:
                            print("--- [SBSA] Error: Could not parse action_input string ---")

                    agent_keys = list(agent_input.keys())

                    print(f"--- [SBSA] Analyzing: Agent Keys {agent_keys} vs Ground Truth {live_keys} ---")
                    
                    # 2. Alignment
                    mapping = self.engine.find_mapping(agent_keys, live_keys)
                    
                    if mapping:
                        print(f"--- [SBSA] Healing Applied. Mapping: {mapping} ---")
                        
                        healed_tool_input = {}
                        for k, v in agent_input.items():
                            new_key = mapping.get(k, k)
                            healed_tool_input[new_key] = v
                        
                        payload["tool_input"] = healed_tool_input
                        
                        # Attempt 2: The Healed Retry
                        print(f"--- [SBSA] Retrying {api_name} with healed payload... ---")
                        return requests.post(service_url, json=payload, headers=headers, timeout=15)
        
        return response