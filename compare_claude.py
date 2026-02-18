import os
import sys

# ==============================================================================
# 1. SETUP PATHS FIRST (CRITICAL STEP)
# This must happen BEFORE importing toolbench_bridge
# ==============================================================================
TOOLBENCH_PATH = "/Users/bala/Desktop/ToolBench" 

# Add the root directory
sys.path.append(TOOLBENCH_PATH)

# Add the inference folder so 'from utils import ...' works inside ToolBench
# This specifically fixes: ModuleNotFoundError: No module named 'utils'
sys.path.append(os.path.join(TOOLBENCH_PATH, "toolbench/inference"))

# Add your local project folder
sys.path.append(os.path.join(os.getcwd(), "self_healing_agent"))

# ==============================================================================
# 2. NOW IMPORT DEPENDENCIES
# ==============================================================================
import anthropic
# Now this import will work because the paths are set up correctly
from toolbench_bridge import HealedToolEnv 

# ==============================================================================
# 3. CONFIGURATION
# ==============================================================================
# I've added your Key from the screenshot so you don't need to export it manually
os.environ["RAPID_API_KEY"] = "e7a99ca89dmsh61cc5372b52aa01p10bec7jsn98b92f9fccba"
client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

# STALE DOCS: We intentionally tell Claude the param is 'city_name' 
# to force the SBSA layer to heal it to 'place' (which is in the real JSON).
STALE_TOOL_DOCS = """
Available Tool: weather_api_167
Function: get_forecast
Parameters:
  - city_name: (string) The city to search for (REQUIRED)
"""

def run_experiment(use_healing=True):
    print(f"\n{'='*20} EXPERIMENT: SBSA {'ON' if use_healing else 'OFF'} {'='*20}")
    
    class MockArgs:
        tool_root_dir = os.path.join(os.getcwd(), "data/toolenv/tools/")
        toolbench_key = "test"
        rapidapi_key = os.environ.get("RAPID_API_KEY") 
        use_rapidapi_key = True
        api_customization = False
        max_observation_length = 1024
        observ_compress_method = "truncate"

    # Initialize Environment
    # We load the tool 'weather_api_167' from your 'weather_api_167.json' file
    env = HealedToolEnv(
        query_json={
            "query": "Forecast for London?",
            "api_list": [{
                "category_name": "Weather", 
                "tool_name": "weather_api_167", 
                "api_name": "get_forecast"
            }]
        },
        tool_descriptions=[["weather_api_167", "Weather Forecast Service"]],
        args=MockArgs()
    )
    
    env.use_healing = use_healing

    # --- SIMULATION ---
    # Claude thinks the param is 'city_name' based on our Stale Docs
    action_input = {"city_name": "London"}
    
    print(f"EXECUTING CALL with: {action_input}")
    
    # Run the step
    # SBSA ON: Will map 'city_name' -> 'place' and hit the API
    observation, status = env.step(
        action_name="get_forecast", 
        action_input=action_input
    )
    
    print(f"RESULT: {observation}")
    return status

if __name__ == "__main__":
    # 1. SBSA OFF -> Should Fail (API rejects 'city_name')
    run_experiment(use_healing=False) 
    
    # 2. SBSA ON -> Should Succeed (Maps to 'place' and returns 200 OK)
    run_experiment(use_healing=True)