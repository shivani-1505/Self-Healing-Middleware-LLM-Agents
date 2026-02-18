import json
import sys
import os

# 1. SETUP: Paths
TOOLBENCH_PATH = "/Users/bala/Desktop/ToolBench" 
sys.path.append(TOOLBENCH_PATH)
sys.path.append(os.path.join(TOOLBENCH_PATH, "toolbench/inference"))
sys.path.append(os.path.join(os.getcwd(), "self_healing_agent"))

from toolbench_bridge import HealedToolEnv

def run_test_query():
    class MockArgs:
        tool_root_dir = os.path.join(os.getcwd(), "data/toolenv/tools/")
        toolbench_key = "your_key_here" 
        rapidapi_key = ""
        use_rapidapi_key = False
        api_customization = False
        max_observation_length = 1024
        observ_compress_method = "truncate"

    args = MockArgs()
    
    query_json = {
        "query": "Get weather conditions for location 12345",
        "api_list": [
            {
                "category_name": "Weather",
                "tool_name": "accuweather", 
                "api_name": "get24HoursConditionsByLocationKey"
            }
        ]
    }

    print("--- [SBSA] Initializing Healed ToolBench Environment ---")
    
    env = HealedToolEnv(
        query_json=query_json,
        tool_descriptions=[["accuweather", "AccuWeather weather service"]],
        retriever=None,
        args=args
    )

    action_name = "get24HoursConditionsByLocationKey"
    
    # FIX: Define as a dictionary (NO single quotes around the whole thing)
    action_input = {"location": "12345", "apiKey": "TEST_KEY"}

    print(f"--- [SBSA] Agent Call: {action_name} | Input: {action_input} ---")

    # Step triggers Interceptor -> Discovery -> SBSA loop
    observation, status_code = env.step(action_name=action_name, action_input=action_input)

    print(f"\n--- [SBSA] Final Observation: {observation}")
    print(f"--- [SBSA] Status Code: {status_code}")

if __name__ == "__main__":
    run_test_query()