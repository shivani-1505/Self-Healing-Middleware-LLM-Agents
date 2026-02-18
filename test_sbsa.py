"""
Simplified test script for SBSA healing without full ToolBench integration.
This tests the core healing functionality directly.
"""
import sys
import os
import json

# Add self_healing_agent to path
sys.path.append(os.path.join(os.getcwd(), "self_healing_agent"))

from core.interceptor import ReliabilityInterceptor
from core.sbsa_engine import SBSAEngine

def test_sbsa_engine():
    """Test the SBSA engine directly"""
    print("=" * 60)
    print("TEST 1: SBSA Engine Direct Test")
    print("=" * 60)
    
    engine = SBSAEngine(threshold=0.2)
    
    # Simulate agent keys vs API keys
    agent_keys = ["location", "unit", "user_id"]
    api_keys = ["geo_identifier", "temp_scale", "customer_ref"]
    
    print(f"\nAgent sent keys: {agent_keys}")
    print(f"API expects keys: {api_keys}")
    
    mapping = engine.find_mapping(agent_keys, api_keys)
    
    print(f"\n✅ SBSA Mapping Result:")
    for agent_key, api_key in mapping.items():
        print(f"   {agent_key} → {api_key}")
    
    return mapping

def test_chaos_api_healing():
    """Test the interceptor with the chaos API"""
    print("\n" + "=" * 60)
    print("TEST 2: Chaos API Healing Test")
    print("=" * 60)
    
    # Note: This requires the chaos API to be running on port 8000
    # Check if it's running
    import requests
    try:
        response = requests.get("http://127.0.0.1:8000/docs", timeout=2)
        print("\n✅ Chaos API is running")
    except:
        print("\n⚠️  WARNING: Chaos API is not running on port 8000")
        print("   Start it with: cd self_healing_agent/tools && python chaos_api.py")
        return
    
    # Create a mock ToolBench-style payload
    # The chaos API expects {"tool_input": {...}}
    stale_payload = {
        "tool_input": {
            "location": "San Francisco",
            "unit": "celsius"
        }
    }
    
    print(f"\n📤 Sending stale payload: {json.dumps(stale_payload, indent=2)}")
    
    # Attempt direct call (should fail)
    print("\n--- Attempt 1: Direct call (should fail) ---")
    response = requests.post("http://127.0.0.1:8000/weather", json=stale_payload)
    print(f"Status Code: {response.status_code}")
    if response.status_code != 200:
        print(f"Error: {response.json()}")
    
    # Now test with the interceptor
    # Note: The current interceptor expects ToolBench's discovery module
    # For this test, we'll create a simpler version
    print("\n--- Attempt 2: With SBSA Healing ---")
    
    # Manually perform the healing steps
    engine = SBSAEngine(threshold=0.2)
    
    # The chaos API expects these keys
    live_keys = ["geo_identifier", "temp_scale"]
    agent_keys = list(stale_payload["tool_input"].keys())
    
    print(f"Agent keys: {agent_keys}")
    print(f"Live API keys: {live_keys}")
    
    mapping = engine.find_mapping(agent_keys, live_keys)
    print(f"Mapping: {mapping}")
    
    # Reconstruct the payload
    healed_tool_input = {mapping[k]: v for k, v in stale_payload["tool_input"].items() if k in mapping}
    healed_payload = {"tool_input": healed_tool_input}
    
    print(f"\n📤 Sending healed payload: {json.dumps(healed_payload, indent=2)}")
    
    response = requests.post("http://127.0.0.1:8000/weather", json=healed_payload)
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    
    if response.status_code == 200:
        print("\n✅ SUCCESS: SBSA healing worked!")
    else:
        print("\n❌ FAILED: Healing did not work")

if __name__ == "__main__":
    print("\n🧪 Self-Healing Agent SBSA Test Suite\n")
    
    # Test 1: SBSA Engine
    test_sbsa_engine()
    
    # Test 2: Chaos API Healing
    test_chaos_api_healing()
    
    print("\n" + "=" * 60)
    print("Tests Complete!")
    print("=" * 60)
