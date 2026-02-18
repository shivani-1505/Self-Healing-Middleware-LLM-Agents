import os
import json
from dotenv import load_dotenv
from litellm import completion
from self_healing_agent.core.interceptor import ReliabilityInterceptor

load_dotenv()

def run_agent_test():
    interceptor = ReliabilityInterceptor()
    url = "http://127.0.0.1:8000/weather"

    # 1. Define the "Stale" Tool for the LLM
    # Note: We are telling the LLM to use 'location', but the API wants 'geo_identifier'
    tools = [
        {
            "type": "function",
            "function": {
                "name": "get_weather",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "location": {"type": "string"},
                        "unit": {"type": "string"}
                    }
                }
            }
        }
    ]

    messages = [{"role": "user", "content": "What is the weather in Paris in celsius?"}]

    print("--- [AGENT] Thinking... ---")
    response = completion(
        model="claude-3-haiku-20240307", # or "gpt-4o"
        messages=messages,
        tools=tools,
        tool_choice="auto"
    )

    tool_call = response.choices[0].message.tool_calls[0]
    arguments = json.loads(tool_call.function.arguments)

    print(f"--- [AGENT] Emitted Tool Call: {arguments} ---")

    # 2. Use the Interceptor to execute the call
    # This is where the "Healing" happens!
    # We pass the LIVE schema fields manually here for the test
    live_fields = ["geo_identifier", "temp_scale"] 
    
    result = interceptor.call_tool(url, arguments)

    print(f"--- [SYSTEM] Final Response: {result.json()} ---")

if __name__ == "__main__":
    run_agent_test()